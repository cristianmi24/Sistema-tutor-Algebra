import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { BookOpenCheck, Play } from "lucide-react";
import { Link, useNavigate } from "react-router-dom";

import { Alert, Badge, Button, Card, EmptyState, PageHeader, Skeleton } from "@/design-system/components";
import { ConsentStatusBanner } from "@/features/auth/components/ConsentStatusBanner";
import { errorMessage } from "@/lib/api";

import { studentApi, studentQueryKeys } from "../api";
import { TutorMascot } from "../components/SequenceExplorer";
import "../curriculum.css";

export function StudentDashboardPage() {
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const sessions = useQuery({ queryKey: studentQueryKeys.sessions, queryFn: studentApi.sessions });
  const curriculum = useQuery({ queryKey: ["curriculum"], queryFn: studentApi.curriculum });
  const start = useMutation({
    mutationFn: (codes: string[]) => studentApi.startSession(codes),
    onSuccess: (session) => {
      void queryClient.invalidateQueries({ queryKey: studentQueryKeys.sessions });
      void navigate(`/student/sessions/${session.id}`);
    },
  });
  const active = sessions.data?.find((s) => s.status === "ACTIVE");
  const modules = new Map<number, NonNullable<typeof curriculum.data>>();
  for (const task of curriculum.data ?? []) {
    const metadata = task.statement.curriculum;
    if (metadata) modules.set(metadata.module, [...(modules.get(metadata.module) ?? []), task]);
  }
  const past = sessions.data?.filter((s) => s.status !== "ACTIVE") ?? [];

  return (
    <>
      <PageHeader
        actions={<TutorMascot />}
        title="Mapa de aprendizaje"
        description="Explora patrones, explica cómo cambian y pon a prueba tus reglas."
      />
      <div className="ds-stack">
        <ConsentStatusBanner />
        {curriculum.isPending && <Skeleton height="10rem" />}
        {curriculum.isError && <Alert tone="error">{errorMessage(curriculum.error)}</Alert>}
        {curriculum.data?.length === 0 && <Alert tone="info">Todavía no hay módulos disponibles para tu cuenta.</Alert>}
        {active && (
          <Card title="Retoma tu sesión" actions={<Badge tone="success">En curso</Badge>}>
            <p>{active.completed_count} de {active.task_count} actividades terminadas.</p>
            <Link to={"/student/sessions/" + active.id} className="ds-button ds-button--primary ds-button--md">
              Continuar
            </Link>
          </Card>
        )}
        <div className="curriculum-map">
        {[...modules].map(([number, tasks]) => (
          <Card key={number} className="curriculum-map__world" title={tasks[0]?.statement.curriculum?.title} description={number >= 1 && number <= 8 ? "Módulo " + String(number) : undefined}>
            {number >= 1 && number <= 8
              ? <ol className="curriculum-map__topics">
                  {tasks.filter((task) => task.statement.curriculum?.topic !== null).map((task) => <li key={task.id}>{task.title}</li>)}
                </ol>
              : <p>{tasks[0]?.statement.curriculum?.objective}</p>}
            {past.some((session) => session.curriculum_module === number && session.completed_count === session.task_count)
              && <p><Badge tone="success">Completado</Badge></p>}
            <Button leadingIcon={<Play size={16} aria-hidden />} loading={start.isPending}
              disabled={Boolean(active) || !sessions.isSuccess} onClick={() => { start.mutate(tasks.map((task) => task.code)); }}>
              {number >= 1 && number <= 8 ? "Iniciar módulo" : "Comenzar"}
            </Button>
          </Card>
        ))}
        </div>
        {start.isError && <Alert tone="error">{errorMessage(start.error)}</Alert>}
        {sessions.isPending && <Skeleton height="6rem" />}
        {sessions.isError && <Alert tone="error">{errorMessage(sessions.error)}</Alert>}
        {sessions.data && !active && past.length === 0 && (
          <Card>
            <EmptyState icon={<BookOpenCheck size={26} />} title="Aún no tienes sesiones" description="Inicia una sesión de trabajo para ver tus actividades." />
          </Card>
        )}
        {past.length > 0 && (
          <Card title="Sesiones anteriores">
            <ul className="session-card__tasks">
              {past.map((s) => (
                <li key={s.id} className="session-card__task">
                  <span>
                    {new Date(s.started_at).toLocaleDateString("es-CO")} · {s.completed_count}/{s.task_count} actividades · {s.help_count} pistas
                  </span>
                  <Link to={`/student/sessions/${s.id}`}>Revisar</Link>
                </li>
              ))}
            </ul>
          </Card>
        )}
      </div>
    </>
  );
}
