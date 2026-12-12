"""Asegura que la evaluación separe el primer intento de la revisión."""

from collections import Counter

import httpx
from app.seed.catalog import seed_catalog
from app.seed.curriculum import task_specs
from sqlalchemy.ext.asyncio import AsyncSession

from tests.conftest import LoginFn, SeededWorld


def test_curriculum_has_distinct_items_and_balanced_module_assessments() -> None:
    specs = task_specs()
    assert len(specs) == 50
    prompts: set[str] = set()
    for task in specs:
        statement = task["statement"]
        questions = statement["questions"]
        counts = Counter(q["phase"] for q in questions)
        if statement["curriculum"].get("standalone"):
            assert counts == {"assessment": 20}
        elif statement["curriculum"]["topic"] is None:
            assert counts == {"assessment": 15}
            assert Counter(q["difficulty"] for q in questions) == {1: 5, 2: 5, 3: 5}
            assert {q["topic"] for q in questions} == set(range(1, 6))
            assert sorted(Counter(q["competency"] for q in questions).values()) == [3] * 5
        else:
            assert counts == {"activation": 1, "teaching": 1, "practice": 5, "assessment": 5, "reflection": 6}
        for question in questions:
            if question["phase"] not in {"practice", "assessment"}:
                continue
            assert question["text"] not in prompts
            prompts.add(question["text"])
    assert len(prompts) == 560


async def test_curriculum_requires_autonomous_submission_before_review(
    client: httpx.AsyncClient, db: AsyncSession, login: LoginFn, world: SeededWorld
) -> None:
    await seed_catalog(db)
    await db.commit()
    headers = await login(world.student_username)
    threshold_url = "/api/v1/research/assessment-thresholds"
    researcher = await login(world.researcher_email)
    changed = await client.put(threshold_url, headers=researcher, json={"satisfactory": 85, "reinforcement": 55})
    assert changed.status_code == 200, changed.text
    invalid = await client.put(threshold_url, headers=researcher, json={"satisfactory": 50, "reinforcement": 55})
    assert invalid.status_code == 422
    assert (await client.get(threshold_url, headers=headers)).status_code == 403
    listing = await client.get("/api/v1/tasks?curriculum=true", headers=headers)
    assert listing.status_code == 200
    module = [task for task in listing.json() if task["statement"]["curriculum"]["module"] == 1]
    assert len(module) == 6
    assert all("solution" not in task for task in module)
    start = await client.post("/api/v1/sessions", headers=headers, json={"task_codes": [t["code"] for t in module]})
    assert start.status_code == 201, start.text
    assert start.json()["context"]["assessment_thresholds"] == {"satisfactory": 85, "reinforcement": 55}
    base = f"/api/v1/sessions/{start.json()['id']}"
    task_id = module[0]["id"]

    async def submit(question: str, representation: str, content: dict) -> httpx.Response:
        return await client.post(
            f"{base}/responses",
            headers=headers,
            json={"task_id": task_id, "question_id": question, "representation": representation, "content": content},
        )

    async def ask_help() -> httpx.Response:
        return await client.post(
            f"{base}/help", headers=headers, json={"task_id": task_id, "question_id": "assessment-1"}
        )

    response = await submit("assessment-1", "NUMERIC", {"value": 4, "reasoning": "Conté el cambio."})
    assert response.status_code == 409
    response = await submit("activation-1", "VERBAL", {"text": "Pondría otro cono en el grupo."})
    assert response.status_code == 201, response.text
    assert response.json()["help"] is None
    response = await submit("teaching-1", "NUMERIC", {"value": 2})
    assert response.status_code == 201, response.text
    for number, value in enumerate([3, 19, 20, None, 15], 1):
        kind, content = ("NUMERIC", {"value": value}) if value else ("VERBAL", {"text": "Lo comparé con 4 y 6."})
        response = await submit(f"practice-{number}", kind, content)
        assert response.status_code == 201, response.text

    initial = await submit("assessment-1", "NUMERIC", {"value": 4, "reasoning": "Conté el cambio."})
    assert initial.status_code == 201, initial.text
    assert initial.json()["response"]["evaluation"] is None
    assert initial.json()["help"] is None
    hidden = await client.get(f"{base}/responses", headers=headers, params={"task_id": task_id})
    assert hidden.json()[-1]["evaluation"] is None
    assert (await ask_help()).status_code == 409
    retry = await submit("assessment-1", "NUMERIC", {"value": 5, "reasoning": "Identifiqué la frase."})
    assert retry.status_code == 409, retry.text

    for number, value in enumerate([18, 6, 12, 42], 2):
        response = await submit(f"assessment-{number}", "NUMERIC", {"value": value, "reasoning": "Apliqué la regla."})
        assert response.status_code == 201, response.text
    assert (await ask_help()).status_code == 200
    retry = await submit("assessment-1", "NUMERIC", {"value": 5, "reasoning": "Identifiqué la frase."})
    assert retry.status_code == 201, retry.text

    result = await client.get(f"{base}/responses", headers=headers, params={"task_id": task_id})
    first_question = [response for response in result.json() if response["question_id"] == "assessment-1"]
    assert [response["evaluation"] for response in first_question] == [
        {"correct": False, "mode": "autonomous"},
        {"correct": True, "mode": "review"},
    ]
    episode = await client.get(f"{base}/interactions", headers=headers, params={"task_id": task_id})
    assert episode.status_code == 200
    assert "HELP_REQUESTED" in {event["event_type"] for event in episode.json()}
