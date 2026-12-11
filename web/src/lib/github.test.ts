import { afterEach, describe, expect, it, vi } from "vitest"
import { listTree } from "./github"

afterEach(() => vi.unstubAllGlobals())

describe("listTree", () => {
  it("lists the paths of a complete tree", async () => {
    vi.stubGlobal("fetch", async () =>
      Response.json({ tree: [{ path: "2026/11/2026-11-11.jsonl", type: "blob" }], truncated: false }),
    )
    expect(await listTree("tiny-terminal/diary", "receipts", 600)).toEqual({
      status: "ok",
      paths: ["2026/11/2026-11-11.jsonl"],
    })
  })

  it("calls a truncated tree unavailable instead of listing part of it as the whole", async () => {
    vi.stubGlobal("fetch", async () =>
      Response.json({ tree: [{ path: "2026/01/2026-01-01.jsonl", type: "blob" }], truncated: true }),
    )
    expect(await listTree("tiny-terminal/diary", "receipts", 600)).toEqual({ status: "unavailable" })
  })

  it("calls a malformed tree entry or non-boolean truncated flag unavailable instead of leaking non-string paths", async () => {
    for (const payload of [
      { tree: [{ path: 123, type: "blob" }], truncated: false },
      { tree: [{ path: "2026/01/2026-01-01.jsonl" }], truncated: false },
      { tree: [{ path: "2026/01/2026-01-01.jsonl", type: "blob" }], truncated: 0 },
    ]) {
      vi.stubGlobal("fetch", async () => Response.json(payload))
      expect(await listTree("tiny-terminal/diary", "receipts", 600)).toEqual({ status: "unavailable" })
    }
  })

  it("lists only files, so a directory or submodule named like one is not read as one", async () => {
    vi.stubGlobal("fetch", async () =>
      Response.json({
        tree: [
          { path: "2026", type: "tree" },
          { path: "2026/12/2026-12-12.jsonl", type: "tree" },
          { path: "2026/12/2026-12-11.jsonl", type: "blob" },
          { path: "2026/12/2026-12-10.jsonl", type: "commit" },
        ],
        truncated: false,
      }),
    )
    expect(await listTree("tiny-terminal/diary", "receipts", 600)).toEqual({
      status: "ok",
      paths: ["2026/12/2026-12-11.jsonl"],
    })
  })
})
