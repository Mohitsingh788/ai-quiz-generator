export type Difficulty = "easy" | "medium" | "hard";
export type BloomLevel = "remember" | "understand" | "apply" | "analyze" | "evaluate" | "create";

export interface MCQ {
  question: string;
  options: [string, string, string, string];
  correct_index: number;
  explanation: string;
  difficulty: Difficulty;
  bloom_level: BloomLevel;
  source_excerpt?: string;
}

export interface GenerateResponse {
  mcqs: MCQ[];
  count: number;
  demo_mode: boolean;
}

export async function generateMcqs(form: FormData): Promise<GenerateResponse> {
  const res = await fetch("/api/generate", { method: "POST", body: form });
  if (!res.ok) throw new Error(`Generate failed: ${res.status}`);
  return res.json();
}

export async function health(): Promise<{ status: string }> {
  const res = await fetch("/api/health");
  return res.json();
}
