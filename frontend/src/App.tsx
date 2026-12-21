import { useState } from "react";

import Layout from "./components/Layout";
import Dashboard from "./pages/Dashboard";

import type { Page } from "./types/navigation";

const pageTitles: Record<Page, string> = {
  dashboard: "Overview",
  vocabulary: "Learn Vocabulary",
  idioms: "Learn Idioms",
  practice: "Practice",
  review: "Review Mistakes",
  progress: "Learning Progress",
};

function App() {
  const [currentPage, setCurrentPage] =
    useState<Page>("dashboard");

  function renderPage() {
    switch (currentPage) {
      case "dashboard":
        return <Dashboard onNavigate={setCurrentPage} />;

      default:
        return (
          <section>
            <h1 className="text-3xl font-bold text-ink">
              {pageTitles[currentPage]}
            </h1>

            <p className="mt-3 text-slate-500">
              This page is under development.
            </p>
          </section>
        );
    }
  }

  return (
    <Layout
      currentPage={currentPage}
      onNavigate={setCurrentPage}
    >
      {renderPage()}
    </Layout>
  );
}

export default App;