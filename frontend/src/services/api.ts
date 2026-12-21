import type {
  Category,
  WordCollection,
  LearningProgress,
  SessionResponse,
  QuestionRequest,
  QuestionResponse,
  AnswerRequest,
  AnswerResponse,
} from "../types/api";

const API_URL =
  import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

async function request<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  const response = await fetch(`${API_URL}${endpoint}`, {
    ...options,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => null);

    throw new Error(
      typeof error?.detail === "string"
        ? error.detail
        : `Request failed: ${response.status}`
    );
  }

  return response.json();
}

export function getVocabulary() {
  return request<WordCollection>("/vocabulary");
}

export function getIdioms() {
  return request<WordCollection>("/idioms");
}

export function searchCollection(
  category: Category,
  search: string
) {
  const params = new URLSearchParams({ search });

  return request<WordCollection>(
    `/${category}?${params.toString()}`
  );
}

export function getProgress(signal?: AbortSignal) {
  return request<LearningProgress>("/progress", {
    signal,
  });
}

export function getMistakes() {
  return request<WordCollection>("/progress/mistakes");
}

export function startSession() {
  return request<SessionResponse>("/practice/session", {
    method: "POST",
  });
}

export function generateQuestion(data: QuestionRequest) {
  return request<QuestionResponse>("/practice/question", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });
}

export function submitAnswer(data: AnswerRequest) {
  return request<AnswerResponse>("/practice/answer", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });
}