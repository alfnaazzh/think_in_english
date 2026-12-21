import {
  LayoutDashboard,
  BookOpen,
  MessageCircle,
  Layers3,
  RotateCcw,
  BarChart3,
} from "lucide-react";

import logo from "../assets/logo.svg";
import type { Page } from "../types/navigation";

interface SidebarProps {
  currentPage: Page;
  onNavigate: (page: Page) => void;
}

const menu = [
  {
    id: "dashboard",
    label: "Overview",
    icon: LayoutDashboard,
  },
  {
    id: "vocabulary",
    label: "Vocabulary",
    icon: BookOpen,
  },
  {
    id: "idioms",
    label: "Idioms",
    icon: MessageCircle,
  },
  {
    id: "practice",
    label: "Practice",
    icon: Layers3,
  },
  {
    id: "review",
    label: "Review Mistakes",
    icon: RotateCcw,
  },
  {
    id: "progress",
    label: "Progress",
    icon: BarChart3,
  },
] as const;

export default function Sidebar({
  currentPage,
  onNavigate,
}: SidebarProps) {
  return (
    <aside className="fixed inset-y-0 left-0 z-40 hidden w-64 flex-col border-r border-slate-200 bg-white px-5 py-7 lg:flex">
      <button
        onClick={() => onNavigate("dashboard")}
        className="mb-10 flex justify-center"
      >
        <img
          src={logo}
          alt="Think in English"
          className="h-28 w-auto object-contain"
        />
      </button>

      <p className="mb-3 px-3 text-[11px] font-semibold tracking-[0.2em] text-slate-400">
        WORKSPACE
      </p>

      <nav className="space-y-2">
        {menu.map(({ id, label, icon: Icon }) => (
          <button
            key={id}
            onClick={() => onNavigate(id)}
            aria-current={
              currentPage === id ? "page" : undefined
            }
            className={`flex w-full items-center gap-3 rounded-xl px-4 py-3.5 text-left text-sm font-medium ${
              currentPage === id
                ? "bg-primary text-white"
                : "text-slate-600 hover:bg-blue-50 hover:text-primary"
            }`}
          >
            <Icon size={20} strokeWidth={1.8} />
            {label}
          </button>
        ))}
      </nav>

      <div className="mt-auto rounded-2xl bg-lime p-5">
        <p className="text-xs font-medium uppercase tracking-widest text-slate-600">
          Daily reminder
        </p>

        <p className="mt-3 font-display text-xl leading-snug text-ink">
          Small words.
          <br />
          Big progress.
        </p>
      </div>

      <div className="mt-6 flex items-center gap-3 border-t border-slate-100 pt-5">
        <div className="flex h-10 w-10 items-center justify-center rounded-full bg-sky font-semibold text-ink">
          A
        </div>

        <div>
          <p className="text-sm font-semibold">Alfina</p>
          <p className="text-xs text-slate-400">
            Personal workspace
          </p>
        </div>
      </div>
    </aside>
  );
}