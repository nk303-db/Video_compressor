import { CastleCard } from "@/components/CastleCard";
import { castles } from "@/data/castles";

export default function CastlesPage() {
  return (
    <main className="mx-auto max-w-5xl px-4 py-10">
      <h1 className="text-2xl font-bold text-stone-900">名城一覧</h1>
      <p className="mt-2 text-stone-600">
        日本100名城のリスト（現在はサンプルデータ）
      </p>

      <ul className="mt-8 grid gap-3 sm:grid-cols-2">
        {castles.map((castle) => (
          <li key={castle.id}>
            <CastleCard castle={castle} />
          </li>
        ))}
      </ul>
    </main>
  );
}
