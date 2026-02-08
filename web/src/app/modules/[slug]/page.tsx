"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import { getModules, type ModuleInfo } from "@/lib/api";

export default function ModuleDetailPage() {
  const { slug } = useParams<{ slug: string }>();
  const [mod, setMod] = useState<ModuleInfo | null>(null);

  useEffect(() => {
    getModules().then((mods) => {
      setMod(mods.find((m) => m.slug === slug) ?? null);
    });
  }, [slug]);

  if (!mod) return <p className="text-gray-500">Loading...</p>;

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">{mod.title}</h1>
      <p className="text-gray-400">{mod.description}</p>
      <div className="space-y-2">
        {mod.lessons.map((lesson) => (
          <Link
            key={lesson}
            href={`/modules/${slug}/${lesson}`}
            className="block p-4 bg-gray-900 border border-gray-800 rounded hover:border-blue-600 transition-colors"
          >
            {lesson}
          </Link>
        ))}
      </div>
    </div>
  );
}
