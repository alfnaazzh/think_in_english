import { useEffect, useState } from "react";

import { getProgress } from "../services/api";
import type { LearningProgress } from "../types/api";

export function useProgress() {
  const [progress, setProgress] =
    useState<LearningProgress | null>(null);

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [revision, setRevision] = useState(0);

  useEffect(() => {
    const controller = new AbortController();

    getProgress(controller.signal)
      .then((data) => {
        if (!controller.signal.aborted) {
          setProgress(data);
        }
      })
      .catch((err: unknown) => {
        if (!controller.signal.aborted) {
          setError(
            err instanceof Error
              ? err.message
              : "Failed to load progress"
          );
        }
      })
      .finally(() => {
        if (!controller.signal.aborted) {
          setLoading(false);
        }
      });

    return () => controller.abort();
  }, [revision]);

  function refresh() {
    setLoading(true);
    setError("");
    setRevision((previous) => previous + 1);
  }

  return {
    progress,
    loading,
    error,
    refresh,
  };
}