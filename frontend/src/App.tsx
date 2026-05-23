import { useState } from "react";
import { useMutation } from "@tanstack/react-query";
import { generateMcqs, type Difficulty, type BloomLevel, type MCQ } from "./api";

export default function App() {
  const [topic, setTopic] = useState("");
  const [pdf, setPdf] = useState<File | null>(null);
  const [count, setCount] = useState(10);
  const [difficulty, setDifficulty] = useState<Difficulty>("medium");
  const [bloom, setBloom] = useState<BloomLevel>("understand");

  const mutation = useMutation({
    mutationFn: async () => {
      const fd = new FormData();
      if (pdf) fd.append("pdf", pdf);
      if (topic) fd.append("topic", topic);
      fd.append("count", String(count));
      fd.append("difficulty", difficulty);
      fd.append("bloom_level", bloom);
      return generateMcqs(fd);
    },
  });

  return (
    <div className="mx-auto max-w-3xl p-6 space-y-6">
      <header>
        <h1 className="text-3xl font-bold text-slate-800">AI Quiz Generator</h1>
        <p className="text-slate-600">PDF or topic → MCQs with explanations.</p>
      </header>

      <section className="space-y-4 rounded-lg border bg-white p-4 shadow-sm">
        <label className="block">
          <span className="text-sm font-medium text-slate-700">PDF source (optional)</span>
          <input
            type="file"
            accept="application/pdf"
            onChange={(e) => setPdf(e.target.files?.[0] ?? null)}
            className="mt-1 block w-full text-sm"
          />
        </label>

        <label className="block">
          <span className="text-sm font-medium text-slate-700">Topic prompt (optional)</span>
          <textarea
            value={topic}
            onChange={(e) => setTopic(e.target.value)}
            rows={3}
            className="mt-1 block w-full rounded border-slate-300"
            placeholder="e.g. Photosynthesis in C3 vs C4 plants"
          />
        </label>

        <div className="grid grid-cols-3 gap-4">
          <label>
            <span className="text-sm font-medium text-slate-700">Count</span>
            <input
              type="number"
              min={1}
              max={50}
              value={count}
              onChange={(e) => setCount(Number(e.target.value))}
              className="mt-1 block w-full rounded border-slate-300"
            />
          </label>
          <label>
            <span className="text-sm font-medium text-slate-700">Difficulty</span>
            <select value={difficulty} onChange={(e) => setDifficulty(e.target.value as Difficulty)} className="mt-1 block w-full rounded border-slate-300">
              <option value="easy">Easy</option>
              <option value="medium">Medium</option>
              <option value="hard">Hard</option>
            </select>
          </label>
          <label>
            <span className="text-sm font-medium text-slate-700">Bloom's level</span>
            <select value={bloom} onChange={(e) => setBloom(e.target.value as BloomLevel)} className="mt-1 block w-full rounded border-slate-300">
              <option value="remember">Remember</option>
              <option value="understand">Understand</option>
              <option value="apply">Apply</option>
              <option value="analyze">Analyze</option>
              <option value="evaluate">Evaluate</option>
              <option value="create">Create</option>
            </select>
          </label>
        </div>

        <button
          onClick={() => mutation.mutate()}
          disabled={mutation.isPending || (!pdf && !topic)}
          className="rounded bg-indigo-600 px-4 py-2 font-medium text-white hover:bg-indigo-700 disabled:opacity-50"
        >
          {mutation.isPending ? "Generating…" : "Generate MCQs"}
        </button>
      </section>

      {mutation.isError && (
        <div className="rounded bg-red-50 p-3 text-sm text-red-700">{(mutation.error as Error).message}</div>
      )}

      {mutation.data && (
        <section className="space-y-4">
          {mutation.data.demo_mode && (
            <div className="rounded border border-yellow-300 bg-yellow-50 p-3 text-sm text-yellow-900">
              <strong>Demo mode.</strong> These MCQs are from a curated pool, not a live LLM. Set <code className="rounded bg-yellow-100 px-1">ANTHROPIC_API_KEY</code> in <code>backend/.env</code> and restart the server to generate real questions grounded in your uploaded source.
            </div>
          )}
          <h2 className="text-xl font-semibold text-slate-800">Generated {mutation.data.count} questions</h2>
          {mutation.data.mcqs.map((m, i) => (
            <McqCard key={i} mcq={m} index={i} />
          ))}
        </section>
      )}
    </div>
  );
}

function McqCard({ mcq, index }: { mcq: MCQ; index: number }) {
  return (
    <article className="rounded-lg border bg-white p-4 shadow-sm">
      <div className="text-xs uppercase tracking-wide text-slate-500">
        Q{index + 1} · {mcq.difficulty} · {mcq.bloom_level}
      </div>
      <p className="mt-1 font-medium text-slate-800">{mcq.question}</p>
      <ol className="mt-3 space-y-1 text-sm">
        {mcq.options.map((opt, i) => (
          <li key={i} className={i === mcq.correct_index ? "font-semibold text-green-700" : "text-slate-700"}>
            {String.fromCharCode(65 + i)}. {opt}
          </li>
        ))}
      </ol>
      <details className="mt-3 text-sm text-slate-600">
        <summary className="cursor-pointer">Explanation</summary>
        <p className="mt-1">{mcq.explanation}</p>
      </details>
    </article>
  );
}
