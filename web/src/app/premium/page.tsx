"use client";

import { useState } from "react";
import { useUser, SignInButton } from "@clerk/nextjs";
import {
  getAdaptivePath,
  submitAssessment,
  getUsage,
  upgradeTier,
  type PathStep,
  type AssessmentResult,
  type UsageData,
} from "@/lib/api";

export default function PremiumPage() {
  const { user, isLoaded, isSignedIn } = useUser();
  const userId = user?.id || "default";

  // Adaptive path state
  const [path, setPath] = useState<PathStep[]>([]);
  const [pathLoading, setPathLoading] = useState(false);

  // Assessment state
  const [lessonSlug, setLessonSlug] = useState("");
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [assessment, setAssessment] = useState<AssessmentResult | null>(null);
  const [assessLoading, setAssessLoading] = useState(false);

  // Usage state
  const [usage, setUsage] = useState<UsageData | null>(null);

  const [error, setError] = useState("");
  const [showUpgrade, setShowUpgrade] = useState(false);
  const [upgradeLoading, setUpgradeLoading] = useState(false);

  const handleError = (e: unknown) => {
    const msg = e instanceof Error ? e.message : "Failed";
    if (msg.includes("403")) {
      setError("You are on the free tier. Please upgrade to Premium to access this feature.");
      setShowUpgrade(true);
    } else {
      setError(msg);
      setShowUpgrade(false);
    }
  };

  const handleUpgrade = async () => {
    setUpgradeLoading(true);
    try {
      await upgradeTier("pro", userId);
      setError("");
      setShowUpgrade(false);
      alert("Successfully upgraded to Premium! You can now use the features.");
    } catch (e: unknown) {
      setError(e instanceof Error ? e.message : "Upgrade failed");
    } finally {
      setUpgradeLoading(false);
    }
  };

  const handlePath = async () => {
    if (!isSignedIn) return;
    setPathLoading(true);
    setError("");
    setShowUpgrade(false);
    try {
      const res = await getAdaptivePath(userId);
      setPath(res.path);
    } catch (e: unknown) {
      handleError(e);
    } finally {
      setPathLoading(false);
    }
  };

  const handleAssess = async () => {
    if (!isSignedIn) return;
    setAssessLoading(true);
    setError("");
    setShowUpgrade(false);
    try {
      const res = await submitAssessment(lessonSlug, question, answer, userId);
      setAssessment(res);
    } catch (e: unknown) {
      handleError(e);
    } finally {
      setAssessLoading(false);
    }
  };

  const handleUsage = async () => {
    if (!isSignedIn) return;
    try {
      setUsage(await getUsage(userId));
    } catch (e: unknown) {
      handleError(e);
    }
  };

  if (!isLoaded) return <div className="p-10">Loading auth...</div>;

  if (!isSignedIn) {
    return (
      <div className="flex flex-col items-center justify-center space-y-6 py-20">
        <h1 className="text-3xl font-bold">Premium Features</h1>
        <p className="text-gray-400">Sign in to access AI-powered learning tools.</p>
        <SignInButton mode="modal">
          <button className="px-6 py-3 bg-blue-600 rounded-lg font-bold hover:bg-blue-500">
            Sign In to Access
          </button>
        </SignInButton>
      </div>
    );
  }

  return (
    <div className="space-y-10 max-w-3xl">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold">Premium Features</h1>
        {/* Simple visual indicator of user ID for debugging/verification */}
        <span className="text-xs text-gray-500 font-mono">User: {userId.slice(0, 8)}...</span>
      </div>

      {error && (
        <div className="p-4 bg-red-900/20 border border-red-800 rounded-lg text-red-200 flex flex-col gap-3">
          <p>{error}</p>
          {showUpgrade && (
            <button
              onClick={handleUpgrade}
              disabled={upgradeLoading}
              className="w-fit px-4 py-2 bg-green-600 rounded font-bold hover:bg-green-500 disabled:opacity-50"
            >
              {upgradeLoading ? "Upgrading..." : "Upgrade to Premium (One-Click)"}
            </button>
          )}
        </div>
      )}

      {/* Adaptive Path */}
      <section className="space-y-4 p-5 bg-gray-900 rounded-lg border border-gray-800">
        <h2 className="text-xl font-semibold">Adaptive Learning Path</h2>
        <p className="text-sm text-gray-400">
          Get a personalized lesson order based on your current progress, powered by AI.
        </p>
        <button
          onClick={handlePath}
          disabled={pathLoading}
          className="px-4 py-2 bg-blue-600 rounded font-medium hover:bg-blue-500 disabled:opacity-50"
        >
          {pathLoading ? "Generating..." : "Generate Path"}
        </button>
        {path.length > 0 && (
          <ol className="list-decimal list-inside space-y-2 text-sm">
            {path.map((s, i) => (
              <li key={i}>
                <span className="font-medium">{s.module}/{s.lesson}</span>
                <span className="text-gray-500 ml-2">— {s.reason}</span>
              </li>
            ))}
          </ol>
        )}
      </section>

      {/* Assessment */}
      <section className="space-y-4 p-5 bg-gray-900 rounded-lg border border-gray-800">
        <h2 className="text-xl font-semibold">AI Assessment</h2>
        <p className="text-sm text-gray-400">
          Submit a free-text answer and get AI-graded feedback.
        </p>
        <input
          placeholder="Lesson slug (e.g., 01-intro)"
          value={lessonSlug}
          onChange={(e) => setLessonSlug(e.target.value)}
          className="w-full p-2 rounded bg-gray-800 border border-gray-700 text-sm"
        />
        <input
          placeholder="Question"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          className="w-full p-2 rounded bg-gray-800 border border-gray-700 text-sm"
        />
        <textarea
          placeholder="Your answer"
          value={answer}
          onChange={(e) => setAnswer(e.target.value)}
          rows={4}
          className="w-full p-2 rounded bg-gray-800 border border-gray-700 text-sm"
        />
        <button
          onClick={handleAssess}
          disabled={assessLoading || !lessonSlug || !question || !answer}
          className="px-4 py-2 bg-blue-600 rounded font-medium hover:bg-blue-500 disabled:opacity-50"
        >
          {assessLoading ? "Grading..." : "Submit for Grading"}
        </button>
        {assessment && (
          <div className="p-4 bg-gray-800 rounded space-y-1">
            <p className="text-lg font-bold">Grade: {assessment.grade}/100</p>
            <p className="text-gray-300">{assessment.feedback}</p>
            <p className="text-xs text-gray-600">Tokens used: {assessment.tokens_used}</p>
          </div>
        )}
      </section>

      {/* Usage */}
      <section className="space-y-4 p-5 bg-gray-900 rounded-lg border border-gray-800">
        <h2 className="text-xl font-semibold">Token Usage</h2>
        <button
          onClick={handleUsage}
          className="px-4 py-2 bg-gray-700 rounded font-medium hover:bg-gray-600"
        >
          Load Usage
        </button>
        {usage && (
          <div className="space-y-2 text-sm">
            <p>Total requests: <span className="font-medium">{usage.total_requests}</span></p>
            <p>Total tokens: <span className="font-medium">{usage.total_tokens}</span></p>
            <p>Total cost: <span className="font-medium">${usage.total_cost_usd.toFixed(6)}</span></p>
            {usage.breakdown.length > 0 && (
              <table className="w-full mt-2">
                <thead>
                  <tr className="text-left text-gray-500 border-b border-gray-700">
                    <th className="pb-1">Route</th>
                    <th className="pb-1">Requests</th>
                    <th className="pb-1">Tokens</th>
                    <th className="pb-1">Cost</th>
                  </tr>
                </thead>
                <tbody>
                  {usage.breakdown.map((b) => (
                    <tr key={b.route} className="border-b border-gray-800/50">
                      <td className="py-1">{b.route}</td>
                      <td className="py-1">{b.requests}</td>
                      <td className="py-1">{b.tokens}</td>
                      <td className="py-1">${b.cost_usd.toFixed(6)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
          </div>
        )}
      </section>
    </div>
  );
}
