import Link from "next/link";

const navItems = [
  { href: "/", label: "ホーム" },
  { href: "/castles", label: "名城一覧" },
  { href: "/records", label: "訪問記録" },
] as const;

export function Header() {
  return (
    <header className="border-b border-stone-200 bg-white/90 backdrop-blur">
      <div className="mx-auto flex h-14 max-w-5xl items-center justify-between px-4">
        <Link href="/" className="font-bold text-stone-900 tracking-tight">
          百名城記録
        </Link>
        <nav className="flex gap-1 text-sm sm:gap-2">
          {navItems.map((item) => (
            <Link
              key={item.href}
              href={item.href}
              className="rounded-lg px-3 py-2 text-stone-600 transition-colors hover:bg-stone-100 hover:text-stone-900"
            >
              {item.label}
            </Link>
          ))}
        </nav>
      </div>
    </header>
  );
}
