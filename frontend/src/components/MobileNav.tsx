import {
  House,
  BookOpen,
  MessageCircle,
  Layers3,
  RotateCcw,
  BarChart3,
} from "lucide-react";

import type { Page } from "../types/navigation";
import "./MobileNav.css";

interface MobileNavProps {
  currentPage: Page;
  onNavigate: (page: Page) => void;
}

const menu = [
  { id: "dashboard", label: "Home", icon: House },
  { id: "vocabulary", label: "Words", icon: BookOpen },
  { id: "idioms", label: "Idioms", icon: MessageCircle },
  { id: "practice", label: "Practice", icon: Layers3 },
  { id: "review", label: "Review", icon: RotateCcw },
  { id: "progress", label: "Progress", icon: BarChart3 },
] as const;

export default function MobileNav({
  currentPage,
  onNavigate,
}: MobileNavProps) {
  const activeIndex = menu.findIndex(
    (item) => item.id === currentPage
  );

  const position =
    ((activeIndex + 0.5) / menu.length) * 100;

  return (
    <nav
      className="floating-nav"
      aria-label="Main navigation"
    >
      <div className="nav-background">
        <div
          className="nav-left"
          style={{
            width: `max(0px, calc(${position}% - 38px))`,
          }}
        />

        <svg
          className="nav-wave"
          style={{ left: `${position}%` }}
          viewBox="0 0 76 80"
          preserveAspectRatio="none"
          aria-hidden="true"
        >
          <path
            d="
              M 0 0
              C 17 0, 8 34, 38 34
              C 68 34, 59 0, 76 0
              L 76 80
              L 0 80
              Z
            "
            fill="white"
          />
        </svg>

        <div
          className="nav-right"
          style={{
            width: `max(0px, calc(${100 - position}% - 38px))`,
          }}
        />
      </div>

      <div className="nav-items">
        {menu.map(({ id, label, icon: Icon }) => (
          <button
            key={id}
            type="button"
            onClick={() => onNavigate(id)}
            aria-current={
              currentPage === id ? "page" : undefined
            }
            className={`nav-item ${
              currentPage === id ? "active" : ""
            }`}
          >
            <span className="nav-icon">
              <Icon size={23} strokeWidth={1.8} />
            </span>

            <span className="nav-label">
              {label}
            </span>
          </button>
        ))}
      </div>
    </nav>
  );
}