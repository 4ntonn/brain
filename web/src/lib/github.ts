/**
 * Reads from public GitHub repositories, server-side and cached (ISR). Every
 * read fails soft: the caller gets a status it can tell apart from content,
 * so "not there" and "GitHub did not answer" never look the same.
 */

export const BRANCH = 'main'

export function githubHeaders(): Record<string, string> {
  const headers: Record<string, string> = { accept: 'application/vnd.github+json' }
  if (process.env.GITHUB_TOKEN) headers.authorization = `Bearer ${process.env.GITHUB_TOKEN}`
  return headers
}

/** A file's text, `missing` on a 404, `unavailable` on anything else (an error, a timeout, a 5xx, a rate limit). */
export type RawRead = { status: 'ok'; text: string } | { status: 'missing' } | { status: 'unavailable' }

export async function readRaw(repo: string, path: string, revalidate: number): Promise<RawRead> {
  try {
    const response = await fetch(`https://raw.githubusercontent.com/${repo}/${BRANCH}/${path}`, {
      next: { revalidate },
      signal: AbortSignal.timeout(6_000),
    })
    if (response.status === 404) return { status: 'missing' }
    return response.ok ? { status: 'ok', text: await response.text() } : { status: 'unavailable' }
  } catch {
    return { status: 'unavailable' }
  }
}

/** One file from a public repository, or undefined on anything but a 200. */
export async function raw(repo: string, path: string, revalidate: number): Promise<string | undefined> {
  const read = await readRaw(repo, path, revalidate)
  return read.status === 'ok' ? read.text : undefined
}

function hasDuplicateKeys(text: string): boolean {
  const stack: Array<Set<string> | null> = []
  let i = 0
  while (i < text.length) {
    const ch = text[i] as string
    if (ch === '"') {
      let j = i + 1
      while (j < text.length && text[j] !== '"') j += text[j] === '\\' ? 2 : 1
      const token = text.slice(i, j + 1)
      let k = j + 1
      while (k < text.length && /\s/.test(text[k] as string)) k += 1
      const top = stack[stack.length - 1]
      if (top && text[k] === ':') {
        let key: string
        try { key = JSON.parse(token) as string } catch { return true }
        if (top.has(key)) return true
        top.add(key)
      }
      i = j + 1
    } else if (ch === '{') {
      stack.push(new Set())
      i += 1
    } else if (ch === '[') {
      stack.push(null)
      i += 1
    } else if (ch === '}' || ch === ']') {
      stack.pop()
      i += 1
    } else i += 1
  }
  return false
}

/**
 * The file paths under `dir` on the branch (relative to it), through the git
 * trees API: `missing` when the directory does not exist, `unavailable` when
 * GitHub did not answer. Only regular-file blobs are files: a directory,
 * submodule, or symlink that happens to be named like one is not a file to read.
 */
export async function listTree(
  repo: string,
  dir: string,
  revalidate: number,
): Promise<{ status: 'ok'; paths: string[] } | { status: 'missing' } | { status: 'unavailable' }> {
  const treeish = dir ? `${BRANCH}:${dir}` : BRANCH
  try {
    const response = await fetch(`https://api.github.com/repos/${repo}/git/trees/${encodeURIComponent(treeish)}?recursive=1`, {
      headers: githubHeaders(),
      next: { revalidate },
      signal: AbortSignal.timeout(8_000),
    })
    if (response.status === 404) return { status: 'missing' }
    if (!response.ok) return { status: 'unavailable' }
    const text = await response.text()
    if (hasDuplicateKeys(text)) return { status: 'unavailable' }
    const body = JSON.parse(text) as { tree?: unknown; truncated?: unknown } | null
    // A truncated tree is only part of the listing: call it unavailable rather
    // than let the caller read the part it got as the whole directory.
    if (
      !body ||
      typeof body !== 'object' ||
      !Array.isArray(body.tree) ||
      (body.truncated !== undefined && body.truncated !== false)
    ) {
      return { status: 'unavailable' }
    }
    const paths: string[] = []
    const seen = new Set<string>()
    for (const entry of body.tree) {
      if (
        !entry ||
        typeof entry !== 'object' ||
        typeof (entry as { path?: unknown }).path !== 'string' ||
        typeof (entry as { type?: unknown }).type !== 'string' ||
        typeof (entry as { mode?: unknown }).mode !== 'string'
      ) {
        return { status: 'unavailable' }
      }
      // A tree or commit entry named like a file (a receipts day file, say)
      // would be read as one, 404, and stop the tally at that gap. A symlink
      // is a blob too (mode 120000), so the mode is what tells a regular
      // file (100644, or 100755 when executable) from a link to one.
      const { type, mode } = entry as { type: string; mode: string }
      // A tree names each path once. The same path twice is a malformed
      // answer, not two files: read as two, a repeated day file would
      // take two slots in the newest-days window and push a real day
      // out of the tally.
      const path = (entry as { path: string }).path
      if (seen.has(path)) return { status: 'unavailable' }
      seen.add(path)
      if (type === 'blob' && (mode === '100644' || mode === '100755')) {
        paths.push((entry as { path: string }).path)
      }
    }
    return { status: 'ok', paths }
  } catch {
    return { status: 'unavailable' }
  }
}
