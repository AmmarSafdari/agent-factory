"use client";

import { useEffect, useState } from "react";
import { getProgress, getModules, type ProgressEntry, type ModuleInfo } from "@/lib/api";

export default function DashboardPage() {
  const [progress, setProgress] = useState<ProgressEntry[]>([]);
  const [modules, setModules] = useState<ModuleInfo[]>([]);

  useEffect(() => {
    getProgress().then(setProgress);
    getModules().then(setModules);
  }, []);

  const totalLessons = modules.reduce((s, m) => s + m.lessons.length, 0);
  const completed = progress.filter((p) => p.completed).length;
  const avgScore =
    progress.filter((p) => p.score != null).length > 0
      ? Math.round(
          progress.filter((p) => p.score != null).reduce((s, p) => s + (p.score ?? 0), 0) /
            progress.filter((p) => p.score != null).length
        )
      : null;

  return (
    <div className="space-y-8">
      <h1 className="text-3xl font-bold">Dashboard</h1>

      {/* Stats */}
      <div className="grid grid-cols-3 gap-4">
        <div className="p-5 bg-gray-900 rounded-lg border border-gray-800 text-center">
          <p className="text-3xl font-bold text-blue-400">{completed}/{totalLessons}</p>
          <p className="text-sm text-gray-500 mt-1">Lessons Completed</p>
        </div>
        <div className="p-5 bg-gray-900 rounded-lg border border-gray-800 text-center">
          <p className="text-3xl font-bold text-green-400">
            {totalLessons > 0 ? Math.round((completed / totalLessons) * 100) : 0}%
          </p>
          <p className="text-sm text-gray-500 mt-1">Overall Progress</p>
        </div>
        <div className="p-5 bg-gray-900 rounded-lg border border-gray-800 text-center">
          <p className="text-3xl font-bold text-yellow-400">{avgScore ?? "—"}%</p>
          <p className="text-sm text-gray-500 mt-1">Avg Quiz Score</p>
        </div>
      </div>

      {/* Progress bar */}
      <div className="w-full bg-gray-800 rounded-full h-3">
        <div
          className="bg-blue-600 h-3 rounded-full transition-all"
          style={{ width: `${totalLessons > 0 ? (completed / totalLessons) * 100 : 0}%` }}
        />
      </div>

      {/* Quiz history table */}
      <h2 className="text-xl font-semibold">Quiz History</h2>
      {progress.length === 0 ? (
        <p className="text-gray-500">No progress recorded yet. Start a lesson!</p>
      ) : (
        <table className="w-full text-sm">
          <thead>
            <tr className="text-left text-gray-500 border-b border-gray-800">
              <th className="pb-2">Lesson</th>
              <th className="pb-2">Status</th>
              <th className="pb-2">Score</th>
              <th className="pb-2">Last Updated</th>
            </tr>
          </thead>
          <tbody>
            {progress.map((p) => (
              <tr key={p.lesson} className="border-b border-gray-800/50">
                <td className="py-2">{p.lesson}</td>
                <td className="py-2">
                  <span
                    className={`px-2 py-0.5 rounded text-xs font-medium ${
                      p.completed ? "bg-green-900 text-green-300" : "bg-yellow-900 text-yellow-300"
                    }`}
                  >
                    {p.completed ? "Done" : "In Progress"}
                  </span>
                </td>
                <td className="py-2">{p.score != null ? `${p.score}%` : "—"}</td>
                <td className="py-2 text-gray-500">{p.updated_at ?? "—"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}
