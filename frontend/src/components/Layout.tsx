import { useEffect, useState } from "react";
import type { ReactNode } from "react";

import {
  PanelBottomClose,
  PanelBottomOpen,
} from "lucide-react";

import MobileNav from "./MobileNav";
import logo from "../assets/logo.svg";

import type { Page } from "../types/navigation";

interface LayoutProps {
  children: ReactNode;
  currentPage: Page;
  onNavigate: (page: Page) => void;
}

export default function Layout({
  children,
  currentPage,
  onNavigate,
}: LayoutProps) {
  const [manualHidden, setManualHidden] = useState(false);
  const [scrollHidden, setScrollHidden] = useState(false);

  const isHidden = manualHidden || scrollHidden;

  useEffect(() => {
    let lastScrollY = window.scrollY;

    function handleScroll() {
      const currentScrollY = Math.max(0, window.scrollY);

      if (currentScrollY < 80) {
        setScrollHidden(false);
      } else if (currentScrollY > lastScrollY + 10) {
        setScrollHidden(true);
      } else if (currentScrollY < lastScrollY - 10) {
        setScrollHidden(false);
      } else {
        return;
      }

      lastScrollY = currentScrollY;
    }

    window.addEventListener("scroll", handleScroll, {
      passive: true,
    });

    return () => {
      window.removeEventListener("scroll", handleScroll);
    };
  }, []);

  function toggleNavigation() {
    if (isHidden) {
      setManualHidden(false);
      setScrollHidden(false);
    } else {
      setManualHidden(true);
    }
  }

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5 md:px-12">
        <button onClick={() => onNavigate("dashboard")}>
          <img
            src={logo}
            alt="Think in English"
            className="h-16 w-auto object-contain md:h-20"
          />
        </button>

        <div className="flex items-center gap-3">
          <div className="hidden text-right sm:block">
            <p className="text-sm font-semibold">
              Alfina
            </p>

            <p className="text-xs text-slate-500">
              Personal workspace
            </p>
          </div>

          <div className="flex h-11 w-11 items-center justify-center rounded-full bg-lime font-semibold text-ink">
            A
          </div>
        </div>
      </header>

      {/* Main content */}
      <main className="mx-auto max-w-7xl px-5 pb-40 pt-5 md:px-12">
        {children}
      </main>

      {/* Floating navigation */}
      <div
        className={`navigation-shell ${
          isHidden ? "is-hidden" : ""
        }`}
      >
        {/* Collapse button */}
        <button
          type="button"
          className="nav-toggle"
          onClick={toggleNavigation}
          aria-expanded={!isHidden}
          aria-controls="learning-navigation"
          aria-label={
            isHidden ? "Show navigation" : "Hide navigation"
          }
          title={
            isHidden ? "Show navigation" : "Hide navigation"
          }
        >
          {isHidden ? (
            <PanelBottomOpen
              size={18}
              strokeWidth={1.7}
            />
          ) : (
            <PanelBottomClose
              size={18}
              strokeWidth={1.7}
            />
          )}
        </button>

        <div
          id="learning-navigation"
          inert={isHidden}
        >
          <MobileNav
            currentPage={currentPage}
            onNavigate={onNavigate}
          />
        </div>
      </div>
    </div>
  );
}