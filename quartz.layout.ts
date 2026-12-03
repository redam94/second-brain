import { PageLayout, SharedLayout } from "./quartz/cfg"
import * as Component from "./quartz/components"
import { compareRecentNotes, isIndexOrGenerated } from "./quartz/util/prerequisites"

// components shared across all pages
export const sharedPageComponents: SharedLayout = {
  head: Component.Head(),
  header: [
    Component.SiteNav({
      links: [
        { label: "Research", href: "Research/_Index", section: "Research/" },
        { label: "Synthesis", href: "Synthesis/_Index", section: "Synthesis/" },
        { label: "Q&A", href: "Questions-and-Answers/_Index", section: "Questions-and-Answers/" },
        { label: "3D graph", href: "static/graph3d/", reload: true },
        { label: "Matthew Reda", href: "https://redam94.github.io/", external: true, wideOnly: true },
      ],
    }),
  ],
  afterBody: [],
  footer: Component.Footer({
    links: {
      GitHub: "https://github.com/redam94/second-brain",
      "llms.txt": "https://redam94.github.io/second-brain/llms.txt",
    },
  }),
}

// components for pages that display a single page (e.g. a single note)
export const defaultContentPageLayout: PageLayout = {
  beforeBody: [
    Component.ConditionalRender({
      component: Component.Breadcrumbs(),
      condition: (page) => page.fileData.slug !== "index",
    }),
    Component.ArticleTitle(),
    Component.ContentMeta(),
    Component.TagList(),
    // prerequisites (depends_on), what the note builds toward (used_by) and its status, before the body
    Component.Prerequisites(),
  ],
  left: [
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
        { Component: Component.ReaderMode() },
      ],
    }),
    Component.Explorer(),
  ],
  right: [
    Component.Graph({
      // the vault is large: tag nodes add ~8k links and the radial force fights the layout
      globalGraph: { showTags: false, enableRadial: false },
    }),
    Component.DesktopOnly(Component.TableOfContents()),
    Component.Backlinks(),
    // the newest notes, on the landing page only: by ingestion date, overview notes first within a day
    Component.ConditionalRender({
      component: Component.RecentNotes({
        title: "Recently added",
        limit: 8,
        showTags: false,
        filter: (file) => !isIndexOrGenerated(file),
        sort: compareRecentNotes,
      }),
      condition: (page) => page.fileData.slug === "index",
    }),
  ],
}

// components for pages that display lists of pages  (e.g. tags or folders)
export const defaultListPageLayout: PageLayout = {
  beforeBody: [Component.Breadcrumbs(), Component.ArticleTitle(), Component.ContentMeta()],
  left: [
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
      ],
    }),
    Component.Explorer(),
  ],
  right: [],
}
