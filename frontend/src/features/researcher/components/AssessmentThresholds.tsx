import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useState, type SubmitEvent } from "react";

import { Alert, Button, Card, Field, Skeleton } from "@/design-system/components";
import { assessmentThresholdSchema, type AssessmentThresholds as Thresholds } from "@/features/student/api";
import { errorMessage } from "@/lib/api";

import { researchApi } from "../api";

const queryKey = ["research", "assessment-thresholds"];

export function AssessmentThresholds() {
  const configuration = useQuery({ queryKey, queryFn: researchApi.assessmentThresholds });

  return (
    <Card title="Umbrales del pilotaje" description="Los cambios se aplican a las sesiones que comiencen después de guardar.">
      {configuration.isPending && <Skeleton height="4rem" />}
      {configuration.isError && <Alert tone="error">{errorMessage(configuration.error)}</Alert>}
      {configuration.data && <ThresholdForm initial={configuration.data} />}
    </Card>
  );
}

function ThresholdForm({ initial }: { initial: Thresholds }) {
  const queryClient = useQueryClient();
  const [satisfactory, setSatisfactory] = useState(String(initial.satisfactory));
  const [reinforcement, setReinforcement] = useState(String(initial.reinforcement));
  const [issue, setIssue] = useState<string | null>(null);
  const save = useMutation({
    mutationFn: researchApi.setAssessmentThresholds,
    onSuccess: (data) => { queryClient.setQueryData(queryKey, data); },
  });

  function submit(event: SubmitEvent<HTMLFormElement>) {
    event.preventDefault();
    const parsed = assessmentThresholdSchema.safeParse({ satisfactory: Number(satisfactory), reinforcement: Number(reinforcement) });
    if (!parsed.success) {
      setIssue("Indica porcentajes enteros. El umbral de refuerzo debe ser menor que el de dominio.");
      return;
    }
    setIssue(null);
    save.mutate(parsed.data);
  }

  return (
    <form className="ds-stack" onSubmit={submit}>
      <div className="ds-inline-actions" style={{ flexWrap: "wrap" }}>
        <Field label="Dominio satisfactorio desde (%)" type="number" min={1} max={100} required
          value={satisfactory} onChange={(event) => { setSatisfactory(event.target.value); }} />
        <Field label="Refuerzo focalizado desde (%)" type="number" min={0} max={99} required
          value={reinforcement} onChange={(event) => { setReinforcement(event.target.value); }} />
      </div>
      {issue && <Alert tone="warning">{issue}</Alert>}
      {save.isError && <Alert tone="error">{errorMessage(save.error)}</Alert>}
      {save.isSuccess && <Alert tone="success">Umbrales guardados.</Alert>}
      <div><Button type="submit" loading={save.isPending}>Guardar umbrales</Button></div>
    </form>
  );
}
