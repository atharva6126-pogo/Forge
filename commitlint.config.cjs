/**
 * Conventional Commits enforcement (commit-msg hook).
 * See docs/development/git-workflow.md and .claude/git-workflow.md.
 *
 * @type {import('@commitlint/types').UserConfig}
 */
module.exports = {
  extends: ["@commitlint/config-conventional"],
  rules: {
    // Allow the scopes we actually use across the monorepo.
    "scope-enum": [
      1,
      "always",
      ["web", "api", "domain", "core", "ai", "ml", "ui", "config", "docs", "ci", "deps", "repo"],
    ],
  },
};
