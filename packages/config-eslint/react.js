import react from "eslint-plugin-react";
import reactHooks from "eslint-plugin-react-hooks";
import globals from "globals";

import base from "./base.js";

/** Base config + React and React-Hooks rules for component packages. */
export default [
  ...base,
  {
    files: ["**/*.{jsx,tsx}"],
    plugins: { react, "react-hooks": reactHooks },
    languageOptions: {
      globals: { ...globals.browser },
      parserOptions: { ecmaFeatures: { jsx: true } },
    },
    settings: { react: { version: "detect" } },
    rules: {
      ...react.configs.recommended.rules,
      ...reactHooks.configs.recommended.rules,
      // Next/modern JSX transform — no React import needed in scope.
      "react/react-in-jsx-scope": "off",
      // TypeScript replaces prop-types.
      "react/prop-types": "off",
    },
  },
];
