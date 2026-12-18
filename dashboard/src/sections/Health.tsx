// Ops strand: pipeline health — the layers the retired nightly ntfy push
// carried (exit codes, hung jobs, log marker counts, stale DBs). Rows are
// structured findings only; raw log lines never reach this document.
//
// Unlike other sections, the tiles must stay visible on a healthy night —
// "Jobs that ran" and "Jobs on the schedule" are the numbers worth seeing even when
// `rows` is empty, so `data.py`'s `_health` never sets `sec.empty` and
// SectionShell always hands this component its children instead of
// short-circuiting to the shell's own empty state (see SectionShell.tsx's
// `showEmpty`). This component owns its own all-clear line instead.

import { CircleCheck } from "lucide-react";
import type { Column, Glossary, Row, Section } from "../types";
import { DataTable } from "../ui/DataTable";
import { EmptyNote } from "../ui/EmptyNote";
import { StatTile } from "../ui/StatTile";
import { formatCell } from "../ui/formatCell";

interface SectionComponentProps {
  sec: Section;
  glossary: Glossary;
  id?: string;
}

// `when` arrives as Phoenix wall time, `YYYY-MM-DD HH:MM` (sortable as
// text). It is read as UTC and formatted in UTC so the reader's own zone
// never shifts it.
const WHEN = /^(\d{4})-(\d{2})-(\d{2}) (\d{2}):(\d{2})$/;
const WHEN_FORMAT = new Intl.DateTimeFormat("en-US", {
  weekday: "short",
  month: "short",
  day: "numeric",
  hour: "numeric",
  minute: "2-digit",
  timeZone: "UTC",
});

function formatWhen(value: string): string {
  const m = WHEN.exec(value);
  if (!m) return value;
  const [y, mo, d, h, mi] = m.slice(1).map(Number);
  // ICU separates the day period with a narrow no-break space.
  return WHEN_FORMAT.format(new Date(Date.UTC(y, mo - 1, d, h, mi))).replace(/\u202f/g, " ");
}

function healthCell(row: Row, col: Column) {
  const value = row[col.key];
  if (col.key === "when" && typeof value === "string") return formatWhen(value);
  return formatCell(value);
}

export function Health({ sec, glossary }: SectionComponentProps) {
  const rows = sec.rows ?? [];
  return (
    <>
      {sec.tiles && sec.tiles.length > 0 && (
        <div className="tiles">
          {sec.tiles.map((tile) => (
            <StatTile key={tile.label} tile={tile} />
          ))}
        </div>
      )}
      {rows.length > 0 ? (
        <DataTable
          columns={sec.columns ?? []}
          rows={rows}
          storageKey="health"
          glossary={glossary}
          renderCell={healthCell}
        />
      ) : (
        <EmptyNote icon={CircleCheck}>
          All healthy — every job ran clean, every database is fresh.
        </EmptyNote>
      )}
    </>
  );
}
