export type Category = "vocabulary" | "idioms";

export type PracticeMode = "typing" | "multiple_choice";

export type WordCollection = Record<string, string>;

export interface LearningProgress {
  sessions: number;
  total_questions: number;
  correct_answers: number;
  incorrect_answers: number;
  accuracy: number;
  mistakes_remaining: number;
}

export interface SessionResponse {
  session_id: string;
}

export interface QuestionRequest {
  category: Category;
  mode: PracticeMode;
  session_id?: string;
  mistakes_only?: boolean;
}

export interface QuestionResponse {
  question_id: string;
  category: Category;
  mode: PracticeMode;
  definition: string;
  choices: string[];
}

export interface AnswerRequest {
  question_id: string;
  answer: string;
}

export interface AnswerResponse {
  category: Category;
  word: string;
  meaning: string;
  user_answer: string;
  correct: boolean;
}                                           