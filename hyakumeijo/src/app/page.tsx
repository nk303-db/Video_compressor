import Link from "next/link";
import { ProgressSummary } from "@/components/ProgressSummary";
import { castles } from "@/data/castles";

export default function Home() {
  const visitedCount = 0;

  return (
    <main className="mx-auto max-w-5xl px-4 py-10">
      <section className="mb-10">
        <h1 className="text-3xl font-bold tracking-tight text-stone-900">
          日本100名城 記録アプリ
        </h1>
        <p className="mt-3 max-w-2xl text-stone-600 leading-relaxed">
          訪問したお城を記録し、100名城の制覇進捗をひと目で確認できます。
        </p>
      </section>

      <div className="grid gap-8 lg:grid-cols-2">
        <ProgressSummary visitedCount={visitedCount} />

        <section className="rounded-2xl border border-stone-200 bg-white p-6 shadow-sm">
          <h2 className="text-lg font-semibold text-stone-900">はじめる</h2>
          <ul className="mt-4 space-y-3">
            <li>
              <Link
                href="/castles"
                className="block rounded-xl border border-stone-200 px-4 py-3 transition-colors hover:border-amber-300 hover:bg-amber-50"
              >
                <span className="font-medium">名城一覧を見る</span>
                <span className="mt-1 block text-sm text-stone-500">
                  登録済み {castles.length} 件（全100件へ拡張予定）
                </span>
              </Link>
            </li>
            <li>
              <Link
                href="/records"
                className="block rounded-xl border border-stone-200 px-4 py-3 transition-colors hover:border-amber-300 hover:bg-amber-50"
              >
                <span className="font-medium">訪問記録をつける</span>
                <span className="mt-1 block text-sm text-stone-500">
                  訪問日・メモを残す（実装予定）
                </span>
              </Link>
            </li>
          </ul>
        </section>
      </div>
    </main>
  );
}
