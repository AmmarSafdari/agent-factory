"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import {
  getLesson,
  getQuiz,
  submitQuiz,
  updateProgress,
  type LessonContent,
  type QuizQuestion,
  type QuizResult,
} from "@/lib/api";

export default function LessonPage() {
  const { slug, lesson } = useParams<{ slug: string; lesson: string }>();
  const [content, setContent] = useState<LessonContent | null>(null);
  const [questions, setQuestions] = useState<QuizQuestion[]>([]);
  const [answers, setAnswers] = useState<Record<string, string>>({});
  const [result, setResult] = useState<QuizResult | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    getLesson(slug, lesson).then(setContent).catch((e) => setError(e.message));
    getQuiz(lesson).then(setQuestions).catch(() => {});
  }, [slug, lesson]);

  const handleSubmit = async () => {
    try {
      const r = await submitQuiz(lesson, answers);
      setResult(r);
      await updateProgress(lesson, true, r.score);
    } catch (e: unknown) {
      setError(e instanceof Error ? e.message : "Submit failed");
    }
  };

  if (error) return <p className="text-red-400">Error: {error}</p>;
  if (!content) return <p className="text-gray-500">Loading...</p>;

  return (
    <div className="space-y-8 max-w-3xl">
      <div>
        <Link href={`/modules/${slug}`} className="text-sm text-blue-400 hover:underline">
          &larr; Back to module
        </Link>
      </div>
      <h1 className="text-3xl font-bold">{lesson}</h1>
      <article className="prose prose-invert max-w-none whitespace-pre-wrap text-gray-300">
        {content.content}
      </article>

      {questions.length > 0 && (
        <section className="space-y-6 border-t border-gray-800 pt-6">
          <h2 className="text-2xl font-bold">Quiz</h2>
          {result ? (
            <div className="p-4 rounded bg-gray-900 border border-gray-800 space-y-2">
              <p className="text-lg font-semibold">
                Score: {result.score}% ({result.correct}/{result.total})
              </p>
              {result.details.map((d) => (
                <p key={d.id} className={d.correct ? "text-green-400" : "text-red-400"}>
                  {d.id}: {d.correct ? "Correct" : `Wrong (expected ${d.expected})`}
                </p>
              ))}
            </div>
          ) : (
            <>
              {questions.map((q) => (
                <div key={q.id} className="space-y-2">
                  <p className="font-medium">{q.question}</p>
                  {q.options.map((opt) => (
                    <label key={opt} className="flex items-center gap-2 cursor-pointer">
                      <input
                        type="radio"
                        name={q.id}
                        value={opt}
                        onChange={() => setAnswers((a) => ({ ...a, [q.id]: opt }))}
                        className="accent-blue-500"
                      />
                      <span className="text-gray-300">{opt}</span>
                    </label>
                  ))}
                </div>
              ))}
              <button
                onClick={handleSubmit}
                className="px-5 py-2 bg-blue-600 rounded font-medium hover:bg-blue-500"
              >
                Submit Quiz
              </button>
            </>
          )}
        </section>
      )}
    </div>
  );
}
