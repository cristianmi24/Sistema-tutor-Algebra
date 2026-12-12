"""Umbrales de evaluación por institución, con valores globales de referencia."""

from __future__ import annotations

import uuid
from typing import Self

from pydantic import BaseModel, ConfigDict, Field, model_validator
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.ops.models import SystemSetting


class AssessmentThresholds(BaseModel):
    model_config = ConfigDict(extra="forbid")

    satisfactory: int = Field(default=80, ge=1, le=100)
    reinforcement: int = Field(default=60, ge=0, le=99)

    @model_validator(mode="after")
    def _increasing(self) -> Self:
        if self.reinforcement >= self.satisfactory:
            raise ValueError("El umbral de refuerzo debe ser menor que el de dominio satisfactorio.")
        return self


def _key(institution_id: uuid.UUID | None) -> str:
    return f"assessment_thresholds:{institution_id}" if institution_id else "assessment_thresholds"


async def get_thresholds(db: AsyncSession, institution_id: uuid.UUID | None) -> AssessmentThresholds:
    setting = await db.get(SystemSetting, _key(institution_id))
    if setting is None and institution_id is not None:
        setting = await db.get(SystemSetting, _key(None))
    return AssessmentThresholds.model_validate(setting.value) if setting else AssessmentThresholds()


async def save_thresholds(
    db: AsyncSession, institution_id: uuid.UUID | None, updated_by: uuid.UUID, thresholds: AssessmentThresholds
) -> None:
    values = thresholds.model_dump()
    stmt = insert(SystemSetting).values(
        key=_key(institution_id),
        value=values,
        updated_by=updated_by,
        description="Umbrales para evaluar los primeros intentos del currículo.",
    )
    from sqlalchemy import func

    await db.execute(
        stmt.on_conflict_do_update(
            index_elements=[SystemSetting.key],
            set_={"value": values, "updated_by": updated_by, "updated_at": func.now()},
        )
    )
