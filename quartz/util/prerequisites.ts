import {
  FilePath,
  FullSlug,
  RelativeURL,
  resolveRelative,
  slugifyFilePath,
  splitAnchor,
  stripSlashes,
} from "./path"

// Pure helpers behind the Prerequisites component: they turn the wikilink strings a note keeps
// in its depends_on and used_by frontmatter into links to the pages of the site.
// This file must stay isomorphic (no node libs), like path.ts.

export interface ParsedWikilink {
  /** The note or file part, as written. Empty for a same-note link such as [[#Heading]]. */
  target: string
  /** "#heading-slug", "#^block-id" or "". */
  anchor: string
  alias?: string
}

export interface ReadingLink {
  /** Text shown to the reader. */
  text: string
  /** Relative URL of the page, or undefined when the target matches no page of the site. */
  href: RelativeURL | undefined
}

/** Page slugs grouped by their lower-cased last segment (the note name). */
export type SlugIndex = Map<string, FullSlug[]>

const wikilinkRegex = /!?\[\[([^\[\]]+?)\]\]/g

/** Split one frontmatter entry such as "[[Dir/Note#Heading|alias]]" (or a bare name) into its parts. */
export function parseWikilink(raw: string): ParsedWikilink {
  const trimmed = raw.trim()
  const inner = trimmed.match(/^!?\[\[(.*)\]\]$/)?.[1] ?? trimmed
  // "\|" is how an alias is written inside a table
  const [path, ...aliasParts] = inner.split(/\\?\|/)
  const alias = aliasParts.join("|").trim()
  const hash = path.indexOf("#")
  const target = (hash === -1 ? path : path.slice(0, hash)).trim()
  const fragment = hash === -1 ? "" : path.slice(hash + 1).trim()
  let anchor = ""
  if (fragment.startsWith("^")) {
    anchor = "#" + fragment
  } else if (fragment !== "") {
    anchor = splitAnchor("#" + fragment)[1]
  }
  return { target, anchor, alias: alias === "" ? undefined : alias }
}

/** Normalise a frontmatter link field (a list, one string or nothing) to one string per link. */
export function linkTargets(value: unknown): string[] {
  const items = Array.isArray(value) ? value : typeof value === "string" ? [value] : []
  const out: string[] = []
  for (const item of items) {
    if (typeof item !== "string" && typeof item !== "number") continue
    const text = item.toString().trim()
    if (text === "") continue
    const links = text.match(wikilinkRegex)
    out.push(...(links ?? [text]))
  }
  return out
}

export function indexSlugs(slugs: FullSlug[]): SlugIndex {
  const index: SlugIndex = new Map()
  for (const slug of slugs) {
    const name = slug.split("/").at(-1)!.toLowerCase()
    const bucket = index.get(name)
    if (bucket) {
      bucket.push(slug)
    } else {
      index.set(name, [slug])
    }
  }
  return index
}

/**
 * Resolve a wikilink target to a page by note name, the way Obsidian and the site's
 * shortest-path links do: a bare name or a partial path matches the page whose slug ends
 * with it. When several pages match, an exact path wins, then a page in the same folder
 * as the current note, then the shortest path.
 */
export function resolveTarget(
  target: string,
  current: FullSlug,
  index: SlugIndex,
): FullSlug | undefined {
  const cleaned = stripSlashes(target.trim())
  if (cleaned === "") return undefined
  const wanted = slugifyFilePath(cleaned as FilePath).toLowerCase()
  const name = wanted.split("/").at(-1)!
  const hits = (index.get(name) ?? []).filter((slug) => {
    const lower = slug.toLowerCase()
    return lower === wanted || lower.endsWith("/" + wanted)
  })
  if (hits.length <= 1) return hits[0]

  const exact = hits.find((slug) => slug.toLowerCase() === wanted)
  if (exact) return exact
  const folder = current.split("/").slice(0, -1).join("/").toLowerCase()
  const local = hits.find((slug) => slug.toLowerCase() === folder + "/" + wanted)
  if (local) return local
  const depth = (slug: string) => slug.split("/").length
  return [...hits].sort((a, b) => depth(a) - depth(b) || (a < b ? -1 : a > b ? 1 : 0))[0]
}

function displayName(target: string): string {
  const segments = stripSlashes(target).split("/")
  const last = segments.at(-1)!.replace(/\.md$/, "")
  // a folder index is known by its folder
  if (segments.length > 1 && /^_?index$/i.test(last)) return segments.at(-2)!
  return last
}

/**
 * The links to show for one frontmatter field. Targets that match no page are kept as plain
 * text (href undefined); repeats, same-note links and links to the current note are dropped.
 */
export function buildReadingLinks(
  value: unknown,
  current: FullSlug,
  index: SlugIndex,
): ReadingLink[] {
  const links: ReadingLink[] = []
  const seen = new Set<string>()
  for (const raw of linkTargets(value)) {
    const { target, anchor, alias } = parseWikilink(raw)
    if (target === "") continue
    const slug = resolveTarget(target, current, index)
    if (slug === current) continue
    const text = alias ?? displayName(target)
    const href = slug ? ((resolveRelative(current, slug) + anchor) as RelativeURL) : undefined
    const key = href ?? "text:" + text.toLowerCase()
    if (seen.has(key)) continue
    seen.add(key)
    links.push({ text, href })
  }
  return links
}

// "ingested" is the default; "complete" is its legacy spelling in older notes
const hiddenStatuses = new Set(["", "ingested", "complete"])

const statusDescriptions: Record<string, string> = {
  grounded: "Every number and quotation was found in the source.",
  reviewed: "Read and accepted by the owner.",
  evergreen: "Maintained as settled knowledge.",
  disputed: "Another note or source contradicts this one.",
  superseded: "A newer note replaces this one.",
}

/** The note's status when it is worth showing: set, and not the default. */
export function visibleStatus(value: unknown): string | undefined {
  if (typeof value !== "string") return undefined
  const status = value.trim().toLowerCase()
  return hiddenStatuses.has(status) ? undefined : status
}

export function statusDescription(status: string): string | undefined {
  return statusDescriptions[status]
}

// Ordering of the "Recently added" list on the landing page.

/** The part of a page's data the recent-notes helpers read. */
export interface RecentNoteData {
  slug?: string
  frontmatter?: { [key: string]: unknown }
}

function noteTags(file: RecentNoteData): string[] {
  const tags = file.frontmatter?.tags
  return Array.isArray(tags) ? tags.map((tag) => String(tag)) : []
}

/** The day a note entered the vault; the site's own dates only say when a file last changed. */
function addedOn(file: RecentNoteData): string {
  return String(file.frontmatter?.date_ingested ?? file.frontmatter?.date_asked ?? "")
}

/** The landing page, folder indexes and generated notes are never "recent notes". */
export function isIndexOrGenerated(file: RecentNoteData): boolean {
  return (
    file.slug === "index" ||
    file.frontmatter?.generated === true ||
    noteTags(file).some((tag) => tag === "type/index" || tag === "source/generated")
  )
}

/**
 * Newest first. A source is ingested as many notes on one day, so within a day its overview
 * note comes first: the list then shows the newest sources, not the chapters of one of them.
 * The rest follow by title; undated notes come last.
 */
export function compareRecentNotes(a: RecentNoteData, b: RecentNoteData): number {
  const [dateA, dateB] = [addedOn(a), addedOn(b)]
  if (dateA !== dateB) return dateA < dateB ? 1 : -1
  const isOverview = (file: RecentNoteData) => noteTags(file).includes("type/overview")
  if (isOverview(a) !== isOverview(b)) return isOverview(a) ? -1 : 1
  const title = (file: RecentNoteData) => String(file.frontmatter?.title ?? "").toLowerCase()
  return title(a).localeCompare(title(b))
}
