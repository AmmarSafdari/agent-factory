import type { Metadata } from "next";
import { ClerkProvider, SignInButton, SignedIn, SignedOut, UserButton } from '@clerk/nextjs'
import "./globals.css";

export const metadata: Metadata = {
  title: "Agent Factory",
  description: "AI Agent Education Platform",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <ClerkProvider>
      <html lang="en">
        <body className="min-h-screen bg-black text-white">
          <nav className="border-b border-gray-800 bg-gray-900">
            <div className="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between">
              <div className="flex items-center gap-6">
                <a href="/" className="text-lg font-bold text-white">Agent Factory</a>
                <a href="/modules" className="text-sm text-gray-400 hover:text-white">Modules</a>
                <a href="/dashboard" className="text-sm text-gray-400 hover:text-white">Dashboard</a>
                <a href="/premium" className="text-sm text-gray-400 hover:text-white">Premium</a>
              </div>
              <div className="flex items-center gap-4">
                <SignedOut>
                  <SignInButton mode="modal">
                    <button className="text-sm bg-blue-600 hover:bg-blue-500 text-white px-3 py-1 rounded">
                      Sign In
                    </button>
                  </SignInButton>
                </SignedOut>
                <SignedIn>
                  <UserButton />
                </SignedIn>
              </div>
            </div>
          </nav>
          <main className="max-w-6xl mx-auto px-4 py-8">{children}</main>
        </body>
      </html>
    </ClerkProvider>
  );
}
