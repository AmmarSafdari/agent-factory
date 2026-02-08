import Link from "next/link";

export default function Home() {
  return (
    <div className="space-y-8 max-w-2xl mx-auto text-center py-16">
      <h1 className="text-4xl font-bold">Agent Factory</h1>
      <p className="text-gray-400 text-lg">
        A zero-backend-LLM course platform for AI agent education.
        Learn to build intelligent agents — deterministic core, optional AI enhancements.
      </p>
      <div className="flex gap-4 justify-center">
        <Link href="/modules" className="px-6 py-3 bg-blue-600 rounded-lg font-medium hover:bg-blue-500">
          Browse Modules
        </Link>
        <Link href="/dashboard" className="px-6 py-3 bg-gray-800 rounded-lg font-medium hover:bg-gray-700">
          My Dashboard
        </Link>
      </div>
    </div>
  );
}
