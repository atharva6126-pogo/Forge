import js from "@eslint/js";
import prettier from "eslint-config-prettier";
import globals from "globals";
import tseslint from "typescript-eslint";

/**
 * Shared base ESLint (flat) config for every TypeScript package in the monorepo.
 *
 * Framework-agnostic on purpose — React lives in ./react, Next.js in ./next.
 * We deliberately use the *non* type-checked recommended set so linting stays
 * fast and does not require a fully wired type-graph in every leaf package;
 * `tsc --noEmit` (the `type-check` task) is the source of truth for types.
 */
export default tseslint.config(
  {
    ignores: ["**/dist/**", "**/.next/**", "**/node_modules/**", "**/.turbo/**", "**/coverage/**"],
  },
  js.configs.recommended,
  ...tseslint.configs.recommended,
  {
    languageOptions: {
      globals: { ...globals.node },
    },
    rules: {
      "@typescript-eslint/consistent-type-imports": [
        "error",
        { prefer: "type-imports", fixStyle: "inline-type-imports" },
      ],
      "@typescript-eslint/no-unused-vars": [
        "error",
        { argsIgnorePattern: "^_", varsIgnorePattern: "^_" },
      ],
    },
  },
  // Keep ESLint out of formatting's lane — Prettier owns style.
  prettier,
);
