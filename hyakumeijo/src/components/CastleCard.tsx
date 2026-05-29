import type { Castle } from "@/types/castle";

type CastleCardProps = {
  castle: Castle;
  visited?: boolean;
};

export function CastleCard({ castle, visited = false }: CastleCardProps) {
  return (
    <article className="flex items-center justify-between rounded-xl border border-stone-200 bg-white px-4 py-3 shadow-sm">
      <div>
        <p className="font-semibold text-stone-900">{castle.name}</p>
        <p className="text-sm text-stone-500">
          {castle.prefecture} · {castle.region}
        </p>
      </div>
      <span
        className={`rounded-full px-2.5 py-1 text-xs font-medium ${
          visited
            ? "bg-amber-100 text-amber-900"
            : "bg-stone-100 text-stone-500"
        }`}
      >
        {visited ? "訪問済" : "未訪問"}
      </span>
    </article>
  );
}
