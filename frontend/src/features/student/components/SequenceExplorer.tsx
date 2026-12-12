import { useId, useState } from "react";

export function SequenceExplorer({ terms }: { terms: number[] }) {
  const [position, setPosition] = useState(1);
  const id = useId();
  const min = Math.min(0, ...terms);
  const max = Math.max(1, ...terms);
  const x = (index: number) => 30 + index * 240 / Math.max(1, terms.length - 1);
  const y = (value: number) => 105 - (value - min) * 82 / (max - min);
  const previous = terms[position - 2];
  const current = terms[position - 1];
  if (current === undefined) return null;

  return (
    <div className="sequence-explorer ds-stack">
      <label htmlFor={id}>Selecciona una posición de la secuencia</label>
      <input id={id} type="range" min={1} max={terms.length} step={1} value={position}
        onChange={(event) => { setPosition(event.target.valueAsNumber); }}
        aria-valuetext={`Posición ${position}, valor ${current}`} />
      <svg viewBox="0 0 300 128" role="img" aria-label="Cada punto relaciona una posición con su valor">
        <path d="M 14 16 V 106 H 285" fill="none" stroke="var(--color-muted)" />
        {terms.map((value, index) => (
          <g key={index}>
            <circle cx={x(index)} cy={y(value)} r={index + 1 === position ? 7 : 4} fill="var(--color-primary)" />
            <text x={x(index)} y="122" textAnchor="middle" fill="var(--color-text)" fontSize="10">{index + 1}</text>
          </g>
        ))}
      </svg>
      <output htmlFor={id}>Posición {position} · Valor {current}
        {previous !== undefined && ` · Cambio desde la anterior: ${current - previous}`}
      </output>
    </div>
  );
}

export function TutorMascot() {
  return (
    <svg viewBox="0 0 88 72" width="88" height="72" aria-hidden="true" className="map-mascot">
      <path d="M9 39c7-20 15-26 34-23 18-1 31 7 36 24-12-2-19 5-24 17-7 11-20 11-26 0C23 45 16 42 9 39Z" fill="var(--color-primary-soft)" stroke="var(--color-primary)" strokeWidth="2.5" />
      <path d="M29 22c1-10 5-16 12-17m14 18c2-9 6-15 13-15M29 45l11 10 14-12" fill="none" stroke="var(--color-primary)" strokeWidth="3" strokeLinecap="round" />
      <circle cx="34" cy="34" r="3" fill="var(--color-primary)" />
      <circle cx="51" cy="34" r="3" fill="var(--color-primary)" />
      <path d="M75 11v11m-6-5.5h12" stroke="var(--color-secondary)" strokeWidth="2.5" strokeLinecap="round" />
    </svg>
  );
}
