import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Validate environment variables at build time (fails the build if invalid).
import "./env.mjs";

const currentDir = dirname(fileURLToPath(import.meta.url));

/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // Emit a self-contained server bundle for small Docker images.
  output: "standalone",
  // Trace files from the monorepo root so workspace deps are included.
  outputFileTracingRoot: join(currentDir, "../../"),
  // Compile the shared workspace UI package from source.
  transpilePackages: ["@forge/ui"],
};

export default nextConfig;
