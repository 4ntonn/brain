/**
 * The home page's data as one snapshot. GitHub Pages serves the page as plain
 * files, so nothing is read at request time: the page renders once at build
 * time from this snapshot (src/lib/load-snapshot.ts) and the browser never
 * fetches it again.
 *
 * A snapshot is public input like everything else the page reads, so
 * checkSnapshot tells a well-formed one from anything else.
 */

import type { Receipts } from './receipts'
import { STAT_METRICS, type Stats } from './stats'

export type HomeSnapshot = {
  generatedAt: string
  receipts: Receipts
  stats: Stats
}

/** The top-level keys the snapshot must carry, every one an object. */
const KEYS: (keyof HomeSnapshot)[] = ['receipts', 'stats']

function isObject(v: unknown): v is Record<string, unknown> {
  return typeof v === 'object' && v !== null && !Array.isArray(v)
}

const RECEIPT_SOURCES = new Set(['live', 'unavailable'])
const STATS_SOURCES = new Set(['live', 'missing', 'unavailable'])
const STAT_SOURCES = new Set<string>(Object.keys(STAT_METRICS))
const DATE = /^\d{4}-\d{2}-\d{2}$/

function isRealDate(value: unknown): value is string {
  if (typeof value !== 'string' || !DATE.test(value)) return false
  const parsed = new Date(`${value}T00:00:00Z`)
  return !Number.isNaN(parsed.getTime()) && parsed.toISOString().slice(0, 10) === value
}

function isStatEntry(value: unknown): boolean {
  return (
    isObject(value) &&
    typeof value.source === 'string' &&
    STAT_SOURCES.has(value.source) &&
    typeof value.metric === 'string' &&
    typeof value.value === 'number' &&
    Number.isSafeInteger(value.value) &&
    value.value >= 0
  )
}

/** The snapshot if it has the expected shape, otherwise undefined. */
export function checkSnapshot(body: unknown): HomeSnapshot | undefined {
  if (!isObject(body) || typeof body.generatedAt !== 'string' || Number.isNaN(Date.parse(body.generatedAt))) {
    return undefined
  }
  for (const key of KEYS) {
    if (!isObject(body[key])) return undefined
  }
  const receipts = body.receipts as Record<string, unknown>
  if (
    typeof receipts.source !== 'string' ||
    !RECEIPT_SOURCES.has(receipts.source) ||
    typeof receipts.url !== 'string' ||
    !Array.isArray(receipts.latest) ||
    !Array.isArray(receipts.tally)
  ) {
    return undefined
  }
  if (
    receipts.source === 'live' &&
    (typeof receipts.head !== 'number' || !Number.isSafeInteger(receipts.head) || receipts.head < 0)
  ) {
    return undefined
  }
  const stats = body.stats as Record<string, unknown>
  if (typeof stats.source !== 'string' || !STATS_SOURCES.has(stats.source) || typeof stats.url !== 'string') {
    return undefined
  }
  if (
    stats.source === 'live' &&
    (!isRealDate(stats.date) || !Array.isArray(stats.stats) || !stats.stats.every(isStatEntry))
  ) {
    return undefined
  }
  return body as HomeSnapshot
}
