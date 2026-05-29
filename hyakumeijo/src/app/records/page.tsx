export default function RecordsPage() {
  return (
    <main className="mx-auto max-w-5xl px-4 py-10">
      <h1 className="text-2xl font-bold text-stone-900">訪問記録</h1>
      <p className="mt-2 text-stone-600">
        訪問したお城の日付やメモを記録するページです。
      </p>

      <div className="mt-8 rounded-2xl border border-dashed border-stone-300 bg-white p-10 text-center">
        <p className="font-medium text-stone-700">まだ記録がありません</p>
        <p className="mt-2 text-sm text-stone-500">
          次のステップ: ローカルストレージまたは DB への保存機能を追加
        </p>
      </div>
    </main>
  );
}
