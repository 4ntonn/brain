import { afterEach, describe, expect, it, vi } from "vitest"
import { apiUrl } from "./api"
import { grandTotal, loadLedger, loadTotals } from "./ledger"
import { loadMind } from "./mind"

const saved = { api: process.env.MIND_API_URL, feed: process.env.MIND_FEED_URL }

afterEach(() => {
  vi.unstubAllGlobals()
  process.env.MIND_API_URL = saved.api
  process.env.MIND_FEED_URL = saved.feed
  if (saved.api === undefined) delete process.env.MIND_API_URL
  if (saved.feed === undefined) delete process.env.MIND_FEED_URL
})

function unset() {
  delete process.env.MIND_API_URL
  delete process.env.MIND_FEED_URL
}

describe("token totals when the ledger API is unreachable", () => {
  it("loadTotals reports no totals, never zeros, when MIND_API_URL is unset", async () => {
    unset()
    const result = await loadTotals()
    expect(result.source).toBe("unavailable")
    expect(result.totals).toBeUndefined()
  })

  it("loadTotals reports no totals when the API refuses the connection", async () => {
    process.env.MIND_API_URL = "http://127.0.0.1:9"
    const result = await loadTotals()
    expect(result.source).toBe("unavailable")
    expect(result.totals).toBeUndefined()
  })

  it("loadLedger reports no totals and no rows when unreachable", async () => {
    unset()
    const feed = await loadLedger()
    expect(feed.source).toBe("unavailable")
    expect(feed.totals).toBeUndefined()
    expect(feed.entries).toEqual([])
  })

  it("loadMind reports no totals when unreachable", async () => {
    unset()
    const feed = await loadMind()
    expect(feed.source).toBe("unavailable")
    expect(feed.totals).toBeUndefined()
  })
})

describe("malformed upstream API payloads and blank env fallback", () => {
  it("apiUrl falls back to MIND_FEED_URL when MIND_API_URL is blank", () => {
    process.env.MIND_API_URL = "   "
    process.env.MIND_FEED_URL = "https://bot.example/mind/"
    expect(apiUrl("/ledger?limit=1")).toBe("https://bot.example/ledger?limit=1")
  })

  it("loadTotals and loadLedger treat malformed totals shapes as unavailable instead of crashing grandTotal", async () => {
    process.env.MIND_API_URL = "https://bot.example"
    for (const payload of [
      { entries: [], totals: "not-an-object" },
      { entries: [], totals: {} },
      { entries: [], totals: { lanes: { mascot: { calls: 1, tokens: { input: 1, output: 1, reasoning: 0, cached: 0, total: 2 } } } } },
      { entries: [], totals: { lanes: { mascot: { calls: 1, tokens: null }, brain: { calls: 0, tokens: { input: 0, output: 0, reasoning: 0, cached: 0, total: 0 } } } } },
    ]) {
      vi.stubGlobal("fetch", vi.fn(async () => Response.json(payload)))
      const totals = await loadTotals()
      expect(totals.source).toBe("unavailable")
      const ledger = await loadLedger()
      expect(ledger.source).toBe("unavailable")
    }

    const goodTotals = {
      lanes: {
        mascot: { calls: 2, tokens: { input: 10, output: 5, reasoning: 0, cached: 0, total: 15 } },
        brain: { calls: 1, tokens: { input: 3, output: 2, reasoning: 0, cached: 0, total: 5 } },
      },
      sources: {},
    }
    vi.stubGlobal("fetch", vi.fn(async () => Response.json({ generatedAt: "2026-12-09T00:00:00Z", totals: goodTotals, entries: [] })))
    const ok = await loadTotals()
    expect(ok.source).toBe("live")
    if (ok.source === "live") {
      expect(grandTotal(ok.totals)).toEqual({
        calls: 3,
        tokens: { input: 13, output: 7, reasoning: 0, cached: 0, total: 20 },
      })
    }
  })

  it("loadMind treats payloads missing valid status or queue as unavailable", async () => {
    process.env.MIND_API_URL = "https://bot.example"
    for (const payload of [
      { reflections: [] },
      { reflections: [], status: null },
      { reflections: [], status: { mode: "langgraph", dryRun: false, model: "m" } },
      { reflections: [], status: { mode: "langgraph", dryRun: false, model: "m", queue: { pending: 0, done: 0, failed: 0 } }, totals: "bad" },
    ]) {
      vi.stubGlobal("fetch", vi.fn(async () => Response.json(payload)))
      const feed = await loadMind()
      expect(feed.source).toBe("unavailable")
    }
  })
})
