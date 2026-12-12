import { useMutation, useQueryClient } from "@tanstack/react-query";
import { useState, type SubmitEvent } from "react";

import { Alert, Button, Card, Select, Textarea } from "@/design-system/components";
import { researchQueryKeys } from "@/features/researcher/api";
import type { Session } from "@/features/student/api";
import { errorMessage } from "@/lib/api";

import { teacherApi, teacherQueryKeys } from "../api";

const CRITERIA = [
  ["Regularidades", "No identifica una regularidad.", "Observa un cambio aislado.", "Describe el patrón con datos.", "Explica qué se conserva y cómo continúa."],
  ["Relaciones", "Las cantidades aparecen sin relación.", "Identifica una de las cantidades.", "Relaciona las cantidades en varios casos.", "Explica cómo varían juntas bajo las condiciones dadas."],
  ["Regla general", "No se observa una regla.", "Propone una operación que funciona en un caso.", "Formula una regla compatible con la construcción.", "Justifica cómo la regla abarca cualquier caso permitido."],
  ["Simbolización", "No hay representación interpretable.", "Usa letras sin definir alguna cantidad.", "Define la variable y escribe una expresión interpretable.", "Conecta cada término de su expresión con la situación."],
  ["Justificación", "Solo presenta el resultado.", "Menciona pasos sin conectarlos con los datos.", "Sustenta su respuesta con datos y operaciones.", "Explica la validez general o encuentra un contraejemplo válido."],
  ["Transferencia", "No se observa aplicación al nuevo caso.", "Reconoce alguna similitud superficial.", "Aplica la estrategia a un caso nuevo.", "Adapta la estrategia y explica las condiciones que se conservan."],
  ["Autonomía", "La evidencia disponible es insuficiente.", "Avanza con orientación frecuente.", "Completa pasos centrales con ayuda puntual.", "Resuelve y comprueba la estrategia por cuenta propia."],
] as const;

export function ReasoningRubric({ session }: { session: Session }) {
  const queryClient = useQueryClient();
  const [taskId, setTaskId] = useState("");
  const [scores, setScores] = useState<Record<string, string>>({});
  const [notes, setNotes] = useState("");
  const save = useMutation({
    mutationFn: () => {
      const descriptors = CRITERIA.flatMap(([criterion, ...levels]) => {
        const score = scores[criterion];
        return score === undefined || score === "" ? [] : [`${criterion} (${score}/3): ${levels[Number(score)] ?? ""}`];
      });
      return teacherApi.createIntervention({
        session_id: session.id, task_id: taskId, intervention_type: "OBSERVATION", visibility: "RESEARCH_ONLY",
        content: ["Rúbrica de razonamiento", ...descriptors, notes.trim()].filter(Boolean).join("\n"),
      });
    },
    onSuccess: () => {
      setScores({});
      setNotes("");
      void queryClient.invalidateQueries({ queryKey: teacherQueryKeys.interventions(session.id) });
      void queryClient.invalidateQueries({ queryKey: researchQueryKeys.sessionTimeline(session.id) });
    },
  });

  function submit(event: SubmitEvent<HTMLFormElement>) {
    event.preventDefault();
    if (taskId && notes.trim() && Object.values(scores).some(Boolean)) save.mutate();
  }

  return (
    <Card title="Valorar el razonamiento" description="Documenta los criterios observados y cita el intento o evento que sustenta el juicio.">
      <details>
        <summary>Abrir rúbrica de 0 a 3</summary>
        <form className="ds-stack" onSubmit={submit}>
          <Select label="Actividad observada" required value={taskId} onChange={(event) => { setTaskId(event.target.value); }}>
            <option value="">Elige una actividad</option>
            {session.tasks.map(({ task }) => <option key={task.id} value={task.id}>{task.title}</option>)}
          </Select>
          {CRITERIA.map(([criterion, ...levels]) => (
            <Select key={criterion} label={criterion} value={scores[criterion] ?? ""}
              onChange={(event) => { setScores({ ...scores, [criterion]: event.target.value }); }}>
              <option value="">Sin valorar</option>
              {levels.map((descriptor, index) => <option key={descriptor} value={index}>{index} · {descriptor}</option>)}
            </Select>
          ))}
          <Textarea label="Evidencia observada o corrección docente" required maxLength={800}
            value={notes} onChange={(event) => { setNotes(event.target.value); }} />
          {save.isError && <Alert tone="error">{errorMessage(save.error)}</Alert>}
          {save.isSuccess && <Alert tone="success">Valoración registrada.</Alert>}
          <div><Button type="submit" loading={save.isPending} disabled={!Object.values(scores).some(Boolean)}>Guardar valoración</Button></div>
        </form>
      </details>
    </Card>
  );
}
