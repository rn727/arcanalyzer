import { afterEach, expect, test, vi } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import ModeratorView from "../src/ModeratorView.jsx";

afterEach(() => {
  cleanup();
  vi.unstubAllGlobals();
});

test("Acceptance Criterion 3: displays submitted reports", async () => {
  const fetchMock = vi.fn().mockResolvedValue({
    ok: true,
    json: async () => [
      {
        id: 1,
        arc_key: "yourname",
        review_index: 0,
        review_text: "Inappropriate review",
        details: "Contains offensive language",
        status: "PENDING",
      },
    ],
  });

  vi.stubGlobal("fetch", fetchMock);

  render(<ModeratorView />);

  expect(await screen.findByText("Moderator Reports")).toBeTruthy();
  expect(await screen.findByText("Inappropriate review")).toBeTruthy();
  expect(screen.getByText("Contains offensive language")).toBeTruthy();
  expect(screen.getByText("PENDING")).toBeTruthy();
});

test("Acceptance Criterion 3: displays multiple submitted reports separately", async () => {
  vi.stubGlobal(
    "fetch",
    vi.fn().mockResolvedValue({
      ok: true,
      json: async () => [
        {
          id: 1,
          arc_key: "yourname",
          review_index: 0,
          review_text: "First reported review",
          details: "First reason",
          status: "PENDING",
        },
        {
          id: 2,
          arc_key: "anotherarc",
          review_index: 1,
          review_text: "Second reported review",
          details: "Second reason",
          status: "DISMISSED",
        },
      ],
    }),
  );

  render(<ModeratorView />);

  expect(await screen.findByText("First reported review")).toBeTruthy();
  expect(screen.getByText("Second reported review")).toBeTruthy();
  expect(screen.getByText("First reason")).toBeTruthy();
  expect(screen.getByText("Second reason")).toBeTruthy();
});