import { afterEach, describe, expect, it, vi } from "vitest"
import { listTree } from "./github"

afterEach(() => vi.unstubAllGlobals())

describe("listTree", () => {
  it("lists the paths of a complete tree", async () => {
    vi.stubGlobal("fetch", async () =>
      Response.json({ tree: [{ path: "2026/11/2026-11-11.jsonl" }], truncated: false }),
    )
    expect(await listTree("tiny-terminal/diary", "receipts", 600)).toEqual({
      status: "ok",
      paths: ["2026/11/2026-11-11.jsonl"],
    })
  })

  it("calls a truncated tree unavailable instead of listing part of it as the whole", async () => {
    vi.stubGlobal("fetch", async () =>
      Response.json({ tree: [{ path: "2026/01/2026-01-01.jsonl" }], truncated: true }),
    )
    expect(await listTree("tiny-terminal/diary", "receipts", 600)).toEqual({ status: "unavailable" })
  })
})
