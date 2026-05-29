import type { Castle } from "@/types/castle";

/** 日本100名城（サンプル。全100件は今後 data/castles.json 等で拡張） */
export const castles: Castle[] = [
  { id: 1, name: "弘前城", prefecture: "青森県", region: "東北" },
  { id: 2, name: "松本城", prefecture: "長野県", region: "中部" },
  { id: 3, name: "姫路城", prefecture: "兵庫県", region: "近畿" },
  { id: 4, name: "彦根城", prefecture: "滋賀県", region: "近畿" },
  { id: 5, name: "熊本城", prefecture: "熊本県", region: "九州" },
  { id: 6, name: "首里城", prefecture: "沖縄県", region: "沖縄" },
  { id: 7, name: "名古屋城", prefecture: "愛知県", region: "中部" },
  { id: 8, name: "大阪城", prefecture: "大阪府", region: "近畿" },
  { id: 9, name: "会津若松城", prefecture: "福島県", region: "東北" },
  { id: 10, name: "松江城", prefecture: "島根県", region: "中国" },
];

export const TOTAL_CASTLES = 100;
