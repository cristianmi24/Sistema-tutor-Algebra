import { useState, type SubmitEvent } from "react";
import { Link } from "react-router-dom";

import { Alert, Badge, Button, Card, Field, PageHeader, Textarea } from "@/design-system/components";
import { errorMessage } from "@/lib/api";

import type { HelpOffer, Question, ResponseOut, Task } from "../api";
import { HelpPanel } from "../components/HelpPanel";
import { PatternView } from "../components/PatternView";
import type { ResponseDraft } from "../components/ResolutionSpace";
import { SequenceExplorer } from "../components/SequenceExplorer";
import { TeacherMessages } from "../components/TeacherMessages";

const PHASES = {
  activation: "Antes de empezar",
  teaching: "Explora la idea",
  practice: "Practica",
  assessment: "Pon a prueba lo aprendido",
  reflection: "Reflexiona sobre tu estrategia",
} as const;

type Phase = keyof typeof PHASES;

interface LessonProps {
  task: Task;
  sessionId: string;
  responses: ResponseOut[];
  readOnly: boolean;
  thresholds: { satisfactory: number; reinforcement: number };
  busy: boolean;
  error: unknown;
  offer: HelpOffer | null;
  decided: "ACCEPTED" | "REJECTED" | null;
  onSubmit: (questionId: string, draft: ResponseDraft) => void;
  onHelp: (questionId: string) => void;
  onFeedback: (action: "ACCEPTED" | "REJECTED" | "REFORMULATE") => void;
  onComplete: () => void;
}

function AnswerForm({ question, busy, requiredReasoning, onSubmit }: {
  question: Question;
  busy: boolean;
  requiredReasoning: boolean;
  onSubmit: (draft: ResponseDraft) => void;
}) {
  const [answer, setAnswer] = useState("");
  const [reasoning, setReasoning] = useState("");
  const [table, setTable] = useState<Record<number, string>>({});
  const representation = question.representations?.[0] ?? "NUMERIC";
  const positions = question.positions ?? [];
  const rows = positions.map((n) => ({ n, value: table[n] ?? "" }));

  function submit(event: SubmitEvent<HTMLFormElement>) {
    event.preventDefault();
    const completed = representation === "TABULAR" ? rows.every((row) => row.value.trim()) : answer.trim();
    if (!completed || (requiredReasoning && !reasoning.trim())) return;
    const content = {
      VERBAL: { text: answer },
      NUMERIC: { value: answer, reasoning },
      SYMBOLIC: { expression: answer, reasoning },
      TABULAR: { rows, reasoning },
      GRAPHIC: { points: rows.map((row) => ({ x: row.n, y: row.value })), reasoning },
    }[representation];
    onSubmit({ representation, content });
  }

  return (
    <form className="ds-stack" onSubmit={submit}>
      {representation === "VERBAL"
        ? <Textarea label="Tu respuesta" value={answer} onChange={(event) => { setAnswer(event.target.value); }} required maxLength={4000} />
        : <>
            {representation === "TABULAR"
              ? <div className="ds-inline-actions" style={{ flexWrap: "wrap" }}>
                  {positions.map((n) => <Field key={n} label={"Cantidad para n = " + String(n)} inputMode="numeric"
                    value={table[n] ?? ""} onChange={(event) => { setTable({ ...table, [n]: event.target.value }); }} required maxLength={32} />)}
                </div>
              : <Field label={representation === "SYMBOLIC" ? "Expresión en n" : "Respuesta numérica"}
                  inputMode={representation === "SYMBOLIC" ? "text" : "numeric"} value={answer}
                  onChange={(event) => { setAnswer(event.target.value); }} required maxLength={120} />}
            <Textarea label={requiredReasoning ? "¿Cómo lo resolviste?" : "¿Cómo lo resolviste? (opcional)"} value={reasoning} onChange={(event) => { setReasoning(event.target.value); }} required={requiredReasoning} maxLength={2000} />
          </>}
      <div><Button type="submit" loading={busy}>Registrar respuesta</Button></div>
    </form>
  );
}

function TestResults({ questions, attempts, thresholds }: {
  questions: Question[];
  attempts: Map<string, ResponseOut[]>;
  thresholds: LessonProps["thresholds"];
}) {
  const initial = (id: string) => attempts.get(id)?.[0]?.evaluation?.correct === true;
  const review = (id: string) => attempts.get(id)?.at(-1);
  const count = (group: Question[]) => group.filter((q) => initial(q.id)).length;
  const reviewed = questions.filter((q) => review(q.id)?.evaluation?.mode === "review");
  const score = 100 * count(questions) / questions.length;
  const outcome = score >= thresholds.satisfactory ? "Dominio satisfactorio" : score >= thresholds.reinforcement ? "Refuerzo focalizado" : "Revisemos las ideas de base";
  const dimensions = [
    ["Tema", (question: Question) => question.topic === undefined ? undefined : String(question.topic)],
    ["Competencia", (question: Question) => question.competency],
    ["Dificultad", (question: Question) => ["Básica", "Intermedia", "Avanzada"][(question.difficulty ?? 0) - 1]],
  ] as const;
  return (
    <Card title="Resultado de la evaluación">
      <p><strong>{outcome}</strong></p>
      <p>Resolución autónoma: {count(questions)} de {questions.length} ({Math.round(score)} %).</p>
      <p>{reviewed.length
        ? `Revisión con retroalimentación: ${reviewed.filter((q) => review(q.id)?.evaluation?.correct === true).length} de ${reviewed.length} ejercicios revisados.`
        : "Todavía no has registrado nuevos intentos en la revisión."}</p>
      {score < thresholds.satisfactory && <p>Vuelve a los ejercicios por comprobar, explica la regla con tus palabras y revisa tu procedimiento.</p>}
      {dimensions.map(([label, groupOf]) => {
        const groups = [...new Set(questions.map(groupOf).filter(Boolean))];
        if (!groups.length) return null;
        return <details key={label}>
          <summary>Desempeño autónomo por {label.toLowerCase()}</summary>
          <ul>{groups.map((group) => {
            const subset = questions.filter((q) => groupOf(q) === group);
            return <li key={group}>{group}: {count(subset)} de {subset.length}</li>;
          })}</ul>
        </details>;
      })}
    </Card>
  );
}

export function CurriculumLesson({ task, sessionId, responses, readOnly, thresholds, busy, error, offer, decided, onSubmit, onHelp, onFeedback, onComplete }: LessonProps) {
  const [step, setStep] = useState(0);
  const [selected, setSelected] = useState<Phase | null>(null);
  const [reviewing, setReviewing] = useState<string | null>(null);
  const [helpQuestion, setHelpQuestion] = useState<string | null>(null);
  const { curriculum, questions } = task.statement;
  if (!curriculum) return null;
  const attempts = new Map<string, ResponseOut[]>();
  for (const response of responses) {
    const current = attempts.get(response.question_id) ?? [];
    current.push(response);
    current.sort((first, second) => first.attempt_number - second.attempt_number);
    attempts.set(response.question_id, current);
  }
  const phases = Object.keys(PHASES).filter((phase): phase is Phase => questions.some((q) => q.phase === phase));
  const complete = questions.every((q) => attempts.has(q.id));
  const unlocked = phases.findIndex((phase) => questions.some((q) => q.phase === phase && !attempts.has(q.id)));
  const currentPhase = selected ?? phases[unlocked < 0 ? phases.length - 1 : unlocked];
  const assessment = questions.filter((q) => q.phase === "assessment");
  const hasAutonomousResults = assessment.every((q) => attempts.has(q.id));
  const example = curriculum.example ?? [];
  const sequence = questions.find((question) => question.phase === "activation")?.terms;
  const errorText = error ? errorMessage(error) : null;

  return (
    <div className="ds-stack">
      <PageHeader title={task.title} eyebrow={curriculum.title} description={curriculum.objective}
        actions={<Link className="ds-button ds-button--secondary ds-button--sm" to={`/student/sessions/${sessionId}`}>Volver al módulo</Link>} />
      <TeacherMessages sessionId={sessionId} taskId={task.id} />
      <nav aria-label="Fases del tema" className="ds-inline-actions" style={{ flexWrap: "wrap" }}>
        {phases.map((phase, index) => (
          <Button key={phase} variant={phase === currentPhase ? "primary" : "secondary"}
            aria-current={phase === currentPhase ? "step" : undefined}
            disabled={unlocked >= 0 && index > unlocked}
            onClick={() => { setSelected(phase); setReviewing(null); }}
          >{PHASES[phase]}</Button>
        ))}
      </nav>
      {selected && unlocked >= 0 && phases[unlocked] !== selected && (
        <div><Button variant="secondary" onClick={() => { setSelected(null); setReviewing(null); }}>Ir a la fase en curso</Button></div>
      )}
      {errorText && <Alert tone="error">{errorText}</Alert>}
      {currentPhase === "teaching" && (
        <Card title="La idea y el ejemplo trabajado">
          <p>{curriculum.explanation}</p>
          {curriculum.component && <p><strong>{curriculum.component}.</strong> {curriculum.evidence}</p>}
          {sequence && <SequenceExplorer terms={sequence} />}
          <p aria-live="polite">{example[step]}</p>
          <div className="ds-inline-actions">
            <Button variant="secondary" disabled={step === 0} onClick={() => { setStep(step - 1); }}>Paso anterior</Button>
            <span>Paso {step + 1} de {example.length}</span>
            <Button variant="secondary" disabled={step + 1 >= example.length} onClick={() => { setStep(step + 1); }}>Paso siguiente</Button>
            <Button variant="ghost" onClick={() => { setStep(0); }}>Volver al inicio</Button>
          </div>
        </Card>
      )}
      {currentPhase === "assessment" && (
        hasAutonomousResults
          ? <TestResults questions={assessment} attempts={attempts} thresholds={thresholds} />
          : <Alert tone="info">Registra primero una respuesta para cada ejercicio. Cuando completes esta parte podrás ver el resultado y revisar tus respuestas.</Alert>
      )}
      {questions.filter((q) => q.phase === currentPhase).map((question, index) => {
        const previous = attempts.get(question.id) ?? [];
        const saved = previous.at(-1);
        const answer = saved?.content.text ?? saved?.content.value ?? saved?.content.expression;
        const correction = saved?.evaluation?.correct;
        const canReview = question.phase === "practice" || (question.phase === "assessment" && hasAutonomousResults);
        const mayHelp = !readOnly && canReview && Boolean(saved) && (correction !== true || helpQuestion === question.id);
        const editing = !readOnly && (!saved || reviewing === question.id);
        return <Card key={question.id} title={`${index + 1}. ${question.text}`}>
          {question.terms && <PatternView pattern={{ kind: "numeric", terms: question.terms }} />}
          {(typeof answer === "string" || typeof answer === "number") && <p>Registraste: {answer}</p>}
          {Array.isArray(saved?.content.rows) && <p>Tu tabla quedó registrada.</p>}
          {correction === true && <Badge tone="success">Coincide</Badge>}
          {correction === false && <Badge tone="warning">Por comprobar</Badge>}
          {!readOnly && saved && canReview && !editing && (
            <div><Button variant="secondary" onClick={() => { setReviewing(question.id); }}>Revisar respuesta</Button></div>
          )}
          {editing && <AnswerForm key={previous.length} question={question} busy={busy}
            requiredReasoning={question.phase === "assessment"}
            onSubmit={(draft) => { setReviewing(null); setHelpQuestion(null); onSubmit(question.id, draft); }} />}
          {mayHelp && <div className="curriculum-help"><HelpPanel offer={helpQuestion === question.id ? offer : null} decided={decided} busy={busy}
            onRequest={() => { setHelpQuestion(question.id); onHelp(question.id); }} onFeedback={onFeedback} /></div>}
        </Card>;
      })}
      {hasAutonomousResults && currentPhase === "reflection" && <TestResults questions={assessment} attempts={attempts} thresholds={thresholds} />}
      {!readOnly && complete && <div><Button loading={busy} onClick={onComplete}>Terminar actividad</Button></div>}
    </div>
  );
}
