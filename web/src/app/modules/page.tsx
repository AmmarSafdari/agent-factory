"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { getModules, type ModuleInfo } from "@/lib/api";

export default function ModulesPage() {
  const [modules, setModules] = useState<ModuleInfo[]>([]);
  const [error, setError] = useState("");

  useEffect(() => {
    getModules().then(setModules).catch((e) => setError(e.message));
  }, []);

  if (error) return <p className="text-red-400">Error: {error}</p>;

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">Course Modules</h1>
      {modules.length === 0 && <p className="text-gray-500">Loading...</p>}
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {modules.map((m) => (
          <Link
            key={m.slug}
            href={`/modules/${m.slug}`}
            className="block p-5 bg-gray-900 border border-gray-800 rounded-lg hover:border-blue-600 transition-colors"
          >
            <h2 className="text-lg font-semibold">{m.title}</h2>
            <p className="text-sm text-gray-400 mt-1">{m.description}</p>
            <p className="text-xs text-gray-600 mt-3">{m.lessons.length} lessons</p>
          </Link>
        ))}
      </div>
    </div>
  );
}
