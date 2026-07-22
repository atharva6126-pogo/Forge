"use client";

import { Logo } from "@forge/ui";
import { motion } from "framer-motion";

import { Button } from "@/components/ui/button";

/**
 * Landing shell. Deliberately minimal — it exists to prove the stack is wired
 * (Next + Tailwind tokens + shadcn primitive + Framer Motion + the shared
 * @forge/ui package). Product surfaces are future work; see docs/USER_FLOWS.md.
 */
export default function HomePage() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center gap-8 p-8 text-center">
      <motion.div
        initial={{ opacity: 0, y: 12 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, ease: "easeOut" }}
        className="flex flex-col items-center gap-6"
      >
        <Logo className="text-primary h-12 w-12" />
        <h1 className="text-4xl font-semibold tracking-tight sm:text-5xl">Forge</h1>
        <p className="text-muted-foreground max-w-md">
          A Personal Operating System for deliberate self-improvement. The engineering foundation is
          in place — features come next.
        </p>
        <Button>Get started</Button>
      </motion.div>
    </main>
  );
}
