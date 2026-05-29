# 百名城記録（hyakumeijo）

日本100名城の訪問記録・制覇進捗を管理する Web アプリです。

## 技術スタック

- [Next.js](https://nextjs.org/) 16（App Router）
- [React](https://react.dev/) 19
- [Tailwind CSS](https://tailwindcss.com/) 4
- TypeScript

## 開発の始め方

```bash
cd hyakumeijo
npm install
npm run dev
```

ブラウザで [http://localhost:3000](http://localhost:3000) を開いてください。

## プロジェクト構成

```
src/
├── app/           # ページ（ホーム / 名城一覧 / 訪問記録）
├── components/    # UI コンポーネント
├── data/          # 名城マスタデータ
└── types/         # 型定義
```

## 今後の実装候補

- 日本100名城 全100件のマスタデータ
- 訪問記録の登録・編集・削除
- 進捗の永続化（localStorage / DB）
- 都道府県・地方でのフィルタ
- 地図表示

## スクリプト

| コマンド        | 説明           |
| --------------- | -------------- |
| `npm run dev`   | 開発サーバー   |
| `npm run build` | 本番ビルド     |
| `npm run start` | 本番サーバー   |
| `npm run lint`  | ESLint         |
