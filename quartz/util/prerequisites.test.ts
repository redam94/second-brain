import test, { describe } from "node:test"
import assert from "node:assert"
import { FullSlug } from "./path"
import {
  buildReadingLinks,
  compareRecentNotes,
  indexSlugs,
  isIndexOrGenerated,
  linkTargets,
  parseWikilink,
  resolveTarget,
  statusDescription,
  visibleStatus,
} from "./prerequisites"

const slugs = [
  "index",
  "Research/_Index",
  "Research/Bayesian-Statistics/_Index",
  "Research/Bayesian-Statistics/Hierarchical-Models",
  "Research/Bayesian-Statistics/Note-v1.2",
  "Research/Bayesian-Statistics/Learning-Path",
  "Research/Econometrics/_Index",
  "Research/Econometrics/Learning-Path",
  "Research/Econometrics/Sub/Shared-Name",
  "Research/Econometrics/Shared-Name",
  "Research/Physics/Deep/Shared-Name",
  "Questions-and-Answers/Q---Does-Peeking-Matter-for-a-Bayesian",
  "Research/Econometrics/R--and--D-at-100-percent",
] as FullSlug[]
const index = indexSlugs(slugs)
const here = "Research/Bayesian-Statistics/Hierarchical-Models" as FullSlug

describe("parseWikilink", () => {
  test("splits target, anchor and alias", () => {
    assert.deepStrictEqual(parseWikilink("[[Note A]]"), {
      target: "Note A",
      anchor: "",
      alias: undefined,
    })
    assert.deepStrictEqual(parseWikilink(" [[Dir/Note A#Some Heading|shown]] "), {
      target: "Dir/Note A",
      anchor: "#some-heading",
      alias: "shown",
    })
    assert.deepStrictEqual(parseWikilink("[[Note A#^blk-1]]"), {
      target: "Note A",
      anchor: "#^blk-1",
      alias: undefined,
    })
    assert.deepStrictEqual(parseWikilink("[[Note A\\|in a table]]").alias, "in a table")
  })

  test("treats a plain string as a target", () => {
    assert.deepStrictEqual(parseWikilink("Plain Name"), {
      target: "Plain Name",
      anchor: "",
      alias: undefined,
    })
  })
})

describe("linkTargets", () => {
  test("accepts a list, a single string or nothing", () => {
    assert.deepStrictEqual(linkTargets(["[[A]]", "[[B|b]]", "", null, 3]), [
      "[[A]]",
      "[[B|b]]",
      "3",
    ])
    assert.deepStrictEqual(linkTargets("[[A]], [[B]]"), ["[[A]]", "[[B]]"])
    assert.deepStrictEqual(linkTargets("Plain"), ["Plain"])
    assert.deepStrictEqual(linkTargets(undefined), [])
    assert.deepStrictEqual(linkTargets(null), [])
    assert.deepStrictEqual(linkTargets({ a: 1 }), [])
  })
})

describe("resolveTarget", () => {
  test("finds a note by its name alone", () => {
    assert.strictEqual(resolveTarget("Hierarchical Models", here, index), here)
    assert.strictEqual(resolveTarget("hierarchical models", here, index), here)
    assert.strictEqual(resolveTarget("Hierarchical Models.md", here, index), here)
    assert.strictEqual(
      resolveTarget("Q - Does Peeking Matter for a Bayesian", here, index),
      "Questions-and-Answers/Q---Does-Peeking-Matter-for-a-Bayesian",
    )
    assert.strictEqual(
      resolveTarget("Note v1.2", here, index),
      "Research/Bayesian-Statistics/Note-v1.2",
    )
    assert.strictEqual(
      resolveTarget("R & D at 100%", here, index),
      "Research/Econometrics/R--and--D-at-100-percent",
    )
  })

  test("finds a note or a folder index by a full or partial path", () => {
    assert.strictEqual(
      resolveTarget("Research/Econometrics/Shared Name", here, index),
      "Research/Econometrics/Shared-Name",
    )
    assert.strictEqual(
      resolveTarget("Deep/Shared Name", here, index),
      "Research/Physics/Deep/Shared-Name",
    )
    assert.strictEqual(
      resolveTarget("Research/Econometrics/_Index", here, index),
      "Research/Econometrics/_Index",
    )
    assert.strictEqual(
      resolveTarget("Econometrics/_Index", here, index),
      "Research/Econometrics/_Index",
    )
  })

  test("prefers an exact path, then the same folder, then the shortest path", () => {
    assert.strictEqual(
      resolveTarget("Learning Path", here, index),
      "Research/Bayesian-Statistics/Learning-Path",
    )
    assert.strictEqual(
      resolveTarget("Learning Path", "Research/Econometrics/Sub/Shared-Name" as FullSlug, index),
      "Research/Bayesian-Statistics/Learning-Path",
    )
    assert.strictEqual(
      resolveTarget("Shared Name", here, index),
      "Research/Econometrics/Shared-Name",
    )
    assert.strictEqual(
      resolveTarget("Shared Name", "Research/Physics/Deep/Other" as FullSlug, index),
      "Research/Physics/Deep/Shared-Name",
    )
    assert.strictEqual(resolveTarget("_Index", here, index), "Research/Bayesian-Statistics/_Index")
    assert.strictEqual(resolveTarget("index", here, index), "index")
  })

  test("returns undefined when no page matches", () => {
    assert.strictEqual(resolveTarget("Missing Note", here, index), undefined)
    assert.strictEqual(resolveTarget("raw/BDA3.pdf", here, index), undefined)
    assert.strictEqual(resolveTarget("Models", here, index), undefined)
    assert.strictEqual(resolveTarget("Wrong/Hierarchical Models", here, index), undefined)
    assert.strictEqual(resolveTarget("", here, index), undefined)
  })
})

describe("buildReadingLinks", () => {
  test("turns frontmatter targets into relative links and plain text", () => {
    const links = buildReadingLinks(
      [
        "[[Note v1.2]]",
        "[[Research/Econometrics/_Index|Econometrics]]",
        "[[Research/Econometrics/_Index]]",
        "[[Q - Does Peeking Matter for a Bayesian#Short Answer]]",
        "[[Missing Note]]",
        "[[raw/BDA3.pdf]]",
        "[[Gone|still shown]]",
      ],
      here,
      index,
    )
    assert.deepStrictEqual(links, [
      { text: "Note v1.2", href: "../../Research/Bayesian-Statistics/Note-v1.2" },
      { text: "Econometrics", href: "../../Research/Econometrics/_Index" },
      {
        text: "Q - Does Peeking Matter for a Bayesian",
        href: "../../Questions-and-Answers/Q---Does-Peeking-Matter-for-a-Bayesian#short-answer",
      },
      { text: "Missing Note", href: undefined },
      { text: "BDA3.pdf", href: undefined },
      { text: "still shown", href: undefined },
    ])
  })

  test("drops repeats, links to the note itself and empty values", () => {
    assert.deepStrictEqual(
      buildReadingLinks(
        ["[[Note v1.2]]", "[[note v1.2]]", "[[Hierarchical Models]]", "[[#Heading]]", ""],
        here,
        index,
      ),
      [{ text: "Note v1.2", href: "../../Research/Bayesian-Statistics/Note-v1.2" }],
    )
    assert.deepStrictEqual(buildReadingLinks(undefined, here, index), [])
    assert.deepStrictEqual(buildReadingLinks([], here, index), [])
  })

  test("names a folder index after its folder", () => {
    assert.deepStrictEqual(
      buildReadingLinks(["[[Research/Econometrics/_Index]]", "[[Nowhere/_Index]]"], here, index),
      [
        { text: "Econometrics", href: "../../Research/Econometrics/_Index" },
        { text: "Nowhere", href: undefined },
      ],
    )
  })

  test("links from the landing page stay inside the site root", () => {
    assert.deepStrictEqual(
      buildReadingLinks("[[Hierarchical Models]]", "index" as FullSlug, index),
      [{ text: "Hierarchical Models", href: "./Research/Bayesian-Statistics/Hierarchical-Models" }],
    )
  })
})

describe("visibleStatus", () => {
  test("shows a status only when it is set and not the default", () => {
    assert.strictEqual(visibleStatus("reviewed"), "reviewed")
    assert.strictEqual(visibleStatus(" Disputed "), "disputed")
    assert.strictEqual(visibleStatus("ingested"), undefined)
    assert.strictEqual(visibleStatus("complete"), undefined)
    assert.strictEqual(visibleStatus(""), undefined)
    assert.strictEqual(visibleStatus(undefined), undefined)
    assert.strictEqual(visibleStatus(["reviewed"]), undefined)
  })

  test("describes the statuses of the vault schema", () => {
    for (const status of ["grounded", "reviewed", "evergreen", "disputed", "superseded"]) {
      assert.ok(statusDescription(status), status)
    }
    assert.strictEqual(statusDescription("something-else"), undefined)
  })
})

describe("recent notes", () => {
  const page = (title: string, date: string | undefined, tags: string[], extra: object = {}) => ({
    slug: title.replace(/ /g, "-"),
    frontmatter: { title, tags, ...(date ? { date_ingested: date } : {}), ...extra },
  })
  const titles = (pages: { frontmatter: { title: string } }[]) =>
    [...pages].sort(compareRecentNotes).map((p) => p.frontmatter.title)

  test("orders by date, then overview notes, then title", () => {
    const pages = [
      page("Abadi 2016 - DP-SGD Algorithm", "2026-11-08", ["type/concept"]),
      page("Zhang 2020 - Overview", "2026-11-08", ["type/overview", "doc/paper"]),
      page("Older Overview", "2026-10-01", ["type/overview"]),
      page("abadi 2016 - Background", "2026-11-08", ["type/definition"]),
      page("Abadi 2016 - Overview", "2026-11-08", ["type/overview"]),
      page("Newest Chapter", "2026-11-09", ["type/concept"]),
      page("Undated Overview", undefined, ["type/overview"]),
    ]
    const expected = [
      "Newest Chapter",
      "Abadi 2016 - Overview",
      "Zhang 2020 - Overview",
      "abadi 2016 - Background",
      "Abadi 2016 - DP-SGD Algorithm",
      "Older Overview",
      "Undated Overview",
    ]
    assert.deepStrictEqual(titles(pages), expected)
    assert.deepStrictEqual(titles([...pages].reverse()), expected)
  })

  test("uses date_asked for saved answers and tolerates missing frontmatter", () => {
    const answer = {
      slug: "Q",
      frontmatter: { title: "Q - Asked", tags: ["type/qa"], date_asked: "2026-11-10" },
    }
    const note = page("Note", "2026-11-09", ["type/concept"])
    const bare = { slug: "bare" }
    assert.deepStrictEqual([bare, note, answer].sort(compareRecentNotes), [answer, note, bare])
    assert.strictEqual(compareRecentNotes(note, note), 0)
  })

  test("leaves out the landing page, index notes and generated notes", () => {
    assert.strictEqual(isIndexOrGenerated(page("Note", "2026-11-09", ["type/concept"])), false)
    assert.strictEqual(isIndexOrGenerated(page("Overview", "2026-11-09", ["type/overview"])), false)
    assert.strictEqual(isIndexOrGenerated({ slug: "bare" }), false)
    assert.strictEqual(isIndexOrGenerated({ slug: "index", frontmatter: { title: "Home" } }), true)
    assert.strictEqual(isIndexOrGenerated(page("Index: Topic", undefined, ["type/index"])), true)
    assert.strictEqual(isIndexOrGenerated(page("Path", "2026-11-09", ["source/generated"])), true)
    assert.strictEqual(
      isIndexOrGenerated(page("Path", "2026-11-09", [], { generated: true })),
      true,
    )
  })
})
