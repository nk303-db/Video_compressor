import { TOTAL_CASTLES } from "@/data/castles";

type ProgressSummaryProps = {
  visitedCount: number;
};

export function ProgressSummary({ visitedCount }: ProgressSummaryProps) {
  const percent = Math.round((visitedCount / TOTAL_CASTLES) * 100);

  return (
    <section className="rounded-2xl border border-stone-200 bg-white p-6 shadow-sm">
      <p className="text-sm font-medium text-stone-500">制覇進捗</p>
      <p className="mt-2 text-4xl font-bold text-stone-900">
        {visitedCount}
        <span className="text-2xl font-normal text-stone-400">
          {" "}
          / {TOTAL_CASTLES}
        </span>
      </p>
      <div className="mt-4 h-3 overflow-hidden rounded-full bg-stone-100">
        <div
          className="h-full rounded-full bg-amber-700 transition-all"
          style={{ width: `${percent}%` }}
        />
      </div>
      <p className="mt-2 text-sm text-stone-500">{percent}% 達成</p>
    </section>
  );
}
