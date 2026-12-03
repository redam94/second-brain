import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"
import style from "./styles/prerequisites.scss"
import { classNames } from "../util/lang"
import {
  buildReadingLinks,
  indexSlugs,
  ReadingLink,
  SlugIndex,
  statusDescription,
  visibleStatus,
} from "../util/prerequisites"

interface Options {
  prerequisitesTitle: string
  buildsTowardTitle: string
  /** A "Builds toward" list longer than this starts collapsed so it does not push the note down. */
  collapseAfter: number
}

const defaultOptions: Options = {
  prerequisitesTitle: "Prerequisites",
  buildsTowardTitle: "Builds toward",
  collapseAfter: 8,
}

// allFiles is the same array for every page of a build, so its slugs are indexed once.
const slugIndexes = new WeakMap<object, SlugIndex>()

function ReadingList({
  title,
  links,
  open,
}: {
  title: string
  links: ReadingLink[]
  open: boolean
}) {
  return (
    <details class="reading-list" open={open}>
      <summary>
        {title} <span class="count">{links.length}</span>
      </summary>
      <ul>
        {links.map((link) => (
          <li>
            {link.href ? (
              <a href={link.href} class="internal">
                {link.text}
              </a>
            ) : (
              <span class="unresolved">{link.text}</span>
            )}
          </li>
        ))}
      </ul>
    </details>
  )
}

export default ((userOpts?: Partial<Options>) => {
  const opts: Options = { ...defaultOptions, ...userOpts }

  const Prerequisites: QuartzComponent = ({
    fileData,
    allFiles,
    displayClass,
  }: QuartzComponentProps) => {
    const frontmatter = fileData.frontmatter
    if (!frontmatter || !fileData.slug) {
      return null
    }

    let slugIndex = slugIndexes.get(allFiles)
    if (!slugIndex) {
      slugIndex = indexSlugs(allFiles.map((file) => file.slug!))
      slugIndexes.set(allFiles, slugIndex)
    }

    const prerequisites = buildReadingLinks(frontmatter.depends_on, fileData.slug, slugIndex)
    const buildsToward = buildReadingLinks(frontmatter.used_by, fileData.slug, slugIndex)
    const status = visibleStatus(frontmatter.status)
    if (prerequisites.length === 0 && buildsToward.length === 0 && !status) {
      return null
    }

    return (
      <nav class={classNames(displayClass, "prerequisites")} aria-label="Reading path">
        {status && (
          <p class="note-status" data-status={status} title={statusDescription(status)}>
            Status: <strong>{status}</strong>
          </p>
        )}
        {prerequisites.length > 0 && (
          <ReadingList title={opts.prerequisitesTitle} links={prerequisites} open={true} />
        )}
        {buildsToward.length > 0 && (
          <ReadingList
            title={opts.buildsTowardTitle}
            links={buildsToward}
            open={buildsToward.length <= opts.collapseAfter}
          />
        )}
      </nav>
    )
  }

  Prerequisites.css = style
  return Prerequisites
}) satisfies QuartzComponentConstructor
