export type Castle = {
  id: number;
  name: string;
  prefecture: string;
  region: string;
};

export type VisitRecord = {
  castleId: number;
  visitedAt: string;
  memo?: string;
};
