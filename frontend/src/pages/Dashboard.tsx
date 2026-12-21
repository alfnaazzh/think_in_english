import {
  ArrowUpRight,
  ArrowRight,
  BookOpen,
  RotateCcw,
  RefreshCw,
  Sparkles,
} from "lucide-react";

import logo from "../assets/logo.svg";
import { useProgress } from "../hooks/useProgress";
import type { Page } from "../types/navigation";

interface DashboardProps {
  onNavigate: (page: Page) => void;
}

export default function Dashboard({
  onNavigate,
}: DashboardProps) {
  const { progress, loading, error, refresh } =
    useProgress();

  const metrics = [
    {
      label: "Questions",
      value: progress?.total_questions,
    },
    {
      label: "Sessions",
      value: progress?.sessions,
    },
    {
      label: "Correct",
      value: progress?.correct_answers,
    },
    {
      label: "Incorrect",
      value: progress?.incorrect_answers,
    },
    {
      label: "To review",
      value: progress?.mistakes_remaining,
    },
  ];

  return (
    <div className="space-y-10">
      <header>
        <div className="mb-3 flex items-center gap-2">
          <Sparkles size={16} className="text-primary" />

          <span className="text-xs font-semibold tracking-widest text-slate-500">
            YOUR LEARNING SPACE
          </span>
        </div>

        <h1 className="text-4xl font-semibold tracking-tight md:text-5xl">
          Welcome back,
          <span className="font-display italic text-primary">
            {" "}Alfina.
          </span>
        </h1>

        <p className="mt-3 text-slate-500">
          A little English every day goes a long way.
        </p>
      </header>

      {/* Hero section */}

      <section className="relative isolate overflow-hidden rounded-[32px] bg-primary p-8 md:p-12">
        <div className="absolute -right-20 -top-28 -z-10 h-80 w-80 rounded-full bg-secondary" />

        <div className="absolute -bottom-24 right-10 -z-10 h-52 w-52 rounded-full bg-sky/40" />

        <div className="relative grid items-center gap-8 md:grid-cols-2">
          <div>
            <span className="inline-block rounded-full bg-lime px-4 py-2 text-xs font-semibold text-ink">
              THE EVERYDAY ENGLISH PROJECT
            </span>

            <h2 className="mt-6 text-4xl font-semibold leading-tight text-white lg:text-6xl">
              Make English
              <span className="block font-display italic text-lime">
                feel natural.
              </span>
            </h2>

            <p className="mt-5 max-w-sm leading-relaxed text-blue-100">
              Picture the idea first. Then find the English
              words to express it.
            </p>

            <button
              onClick={() => onNavigate("practice")}
              className="mt-7 flex items-center gap-3 rounded-full bg-lime px-6 py-3.5 font-semibold text-ink hover:-translate-y-1"
            >
              Start practice
              <ArrowRight size={18} />
            </button>
          </div>

          <div className="hidden justify-center md:flex">
            <div className="flex h-64 w-64 rotate-6 items-center justify-center rounded-[48px] bg-white/95 p-7 shadow-2xl transition-transform duration-500 hover:rotate-0">
              <img
                src={logo}
                alt="Think in English"
                className="w-full object-contain"
              />
            </div>
          </div>
        </div>
      </section>

      {/* Learning activities */}

      <section>
        <p className="mb-2 text-xs font-semibold tracking-widest text-primary">
          01 / EXPLORE
        </p>

        <h2 className="mb-5 text-2xl font-semibold">
          What are we learning today?
        </h2>

        <div className="grid gap-5 md:grid-cols-2">
          <button
            onClick={() => onNavigate("vocabulary")}
            className="group rounded-[28px] bg-sky p-7 text-left hover:-translate-y-1 hover:shadow-lg"
          >
            <div className="flex items-start justify-between">
              <span className="font-display text-6xl">
                Aa
              </span>

              <ArrowUpRight
                size={25}
                className="transition-transform group-hover:translate-x-1 group-hover:-translate-y-1"
              />
            </div>

            <h3 className="mt-10 text-2xl font-semibold">
              Vocabulary
            </h3>

            <p className="mt-2 text-sm text-slate-700">
              Find the right words to express yourself.
            </p>
          </button>

          <button
            onClick={() => onNavigate("idioms")}
            className="group rounded-[28px] bg-lime p-7 text-left hover:-translate-y-1 hover:shadow-lg"
          >
            <div className="flex items-start justify-between">
              <span className="font-display text-6xl">
                “ ”
              </span>

              <ArrowUpRight
                size={25}
                className="transition-transform group-hover:translate-x-1 group-hover:-translate-y-1"
              />
            </div>

            <h3 className="mt-10 text-2xl font-semibold">
              Idioms
            </h3>

            <p className="mt-2 text-sm text-slate-700">
              Discover expressions beyond literal meanings.
            </p>
          </button>
        </div>
      </section>

      {/* Learning progress */}

      <section>
        <div className="mb-5 flex items-center justify-between">
          <div>
            <p className="mb-2 text-xs font-semibold tracking-widest text-primary">
              02 / YOUR JOURNEY
            </p>

            <h2 className="text-2xl font-semibold">
              Progress at a glance
            </h2>
          </div>

          <button
            onClick={refresh}
            aria-label="Refresh progress"
            disabled={loading}
            className="rounded-full border border-slate-200 bg-white p-3 hover:bg-blue-50"
          >
            <RefreshCw
              size={18}
              className={loading ? "animate-spin" : ""}
            />
          </button>
        </div>

        {error && (
          <div className="mb-4 rounded-2xl bg-red-50 p-4 text-sm text-red-700">
            Could not load progress. Make sure FastAPI is running.
          </div>
        )}

        <div className="rounded-[28px] border border-slate-200 bg-white p-7">
          <div className="flex flex-col items-center gap-8 lg:flex-row">
            <div className="relative flex h-36 w-36 shrink-0 items-center justify-center">
              <svg
                viewBox="0 0 120 120"
                className="-rotate-90"
              >
                <circle
                  cx="60"
                  cy="60"
                  r="48"
                  fill="none"
                  stroke="#E2E8F0"
                  strokeWidth="10"
                />

                <circle
                  cx="60"
                  cy="60"
                  r="48"
                  fill="none"
                  stroke="#2373F4"
                  strokeWidth="10"
                  strokeLinecap="round"
                  pathLength="100"
                  strokeDasharray={`${progress?.accuracy ?? 0} 100`}
                  className="transition-all duration-700"
                />
              </svg>

              <div className="absolute text-center">
                <p className="text-3xl font-bold">
                  {loading || !progress
                    ? "—"
                    : `${progress.accuracy}%`}
                </p>

                <p className="text-xs text-slate-500">
                  Accuracy
                </p>
              </div>
            </div>

            <div className="grid w-full flex-1 grid-cols-2 gap-6 sm:grid-cols-3 xl:grid-cols-5">
              {metrics.map((metric) => (
                <div key={metric.label}>
                  <p className="text-3xl font-semibold">
                    {loading
                      ? "—"
                      : metric.value ?? "—"}
                  </p>

                  <p className="mt-2 text-sm text-slate-500">
                    {metric.label}
                  </p>
                </div>
              ))}
            </div>
          </div>

          <button
            onClick={() => onNavigate("progress")}
            className="mt-6 flex items-center gap-2 text-sm font-semibold text-primary hover:underline"
          >
            View learning progress
            <ArrowRight size={16} />
          </button>
        </div>
      </section>

      {/* Review mistakes */}

      <section className="flex flex-wrap items-center justify-between gap-5 rounded-[28px] bg-blue-50 p-6">
        <div className="flex items-center gap-4">
          <div className="rounded-2xl bg-secondary p-4 text-white">
            <RotateCcw size={24} />
          </div>

          <div>
            <h3 className="text-lg font-semibold">
              Learn from your mistakes
            </h3>

            <p className="mt-1 text-sm text-slate-500">
              Revisit words that need more practice.
            </p>
          </div>
        </div>

        <button
          onClick={() => onNavigate("review")}
          className="flex items-center gap-2 rounded-full bg-lime px-5 py-3 text-sm font-semibold hover:-translate-y-1"
        >
          <BookOpen size={17} />
          Review mistakes
        </button>
      </section>
    </div>
  );
}