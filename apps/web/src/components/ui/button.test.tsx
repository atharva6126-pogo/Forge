import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { Button } from "@/components/ui/button";

describe("Button", () => {
  it("renders its children as a button", () => {
    render(<Button>Forge</Button>);
    expect(screen.getByRole("button", { name: "Forge" })).toBeInTheDocument();
  });

  it("renders as a child element when asChild is set", () => {
    // An external href keeps this focused on Slot polymorphism; an internal path
    // would (correctly) trip Next's no-html-link-for-pages rule.
    render(
      <Button asChild>
        <a href="https://example.com">Link</a>
      </Button>,
    );
    expect(screen.getByRole("link", { name: "Link" })).toBeInTheDocument();
  });
});
