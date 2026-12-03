import { joinSegments, pathToRoot } from "../util/path"
import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"

export interface NavLink {
  label: string
  /** Path from the site root, or a full URL when `external` is set. */
  href: string
  /** Slug prefix that marks this link as the current section. */
  section?: string
  external?: boolean
  /** Static pages outside the note router need a full page load. */
  reload?: boolean
  /** Hidden on narrow screens, where only the main sections fit. */
  wideOnly?: boolean
}

interface Options {
  links: NavLink[]
}

/**
 * The slim frosted bar that redam94.github.io and its project sites share:
 * site name on the left, a few section links on the right.
 */
export default ((opts: Options) => {
  const SiteNav: QuartzComponent = ({ fileData, cfg }: QuartzComponentProps) => {
    const slug = fileData.slug ?? ""
    const base = pathToRoot(fileData.slug!)
    return (
      <div class="site-nav">
        <nav class="site-nav-inner" aria-label="Main">
          <a class="site-nav-brand" href={base} aria-label={`${cfg.pageTitle}, home`}>
            <svg viewBox="0 0 32 32" aria-hidden="true">
              <path
                d="M4 24.5 C9 24.5 11 8 16 8 S23 24.5 28 24.5"
                fill="none"
                stroke="#c3cf8f"
                stroke-width="2.6"
                stroke-linecap="round"
              />
            </svg>
            <span>{cfg.pageTitle}</span>
          </a>
          <ul class="site-nav-links">
            {opts.links.map((link) => (
              <li class={link.wideOnly ? "site-nav-wide" : undefined}>
                <a
                  href={link.external ? link.href : joinSegments(base, link.href)}
                  aria-current={link.section && slug.startsWith(link.section) ? "true" : undefined}
                  data-router-ignore={link.reload || link.external ? true : undefined}
                >
                  {link.label}
                </a>
              </li>
            ))}
          </ul>
        </nav>
      </div>
    )
  }

  SiteNav.css = `
.site-nav {
  position: fixed;
  inset: 0 0 auto 0;
  z-index: 100;
  background: rgba(22, 22, 23, 0.88);
  -webkit-backdrop-filter: saturate(180%) blur(20px);
  backdrop-filter: saturate(180%) blur(20px);
  color: #f5f5f7;
}

.site-nav-inner {
  display: flex;
  align-items: center;
  gap: clamp(12px, 2.4vw, 24px);
  box-sizing: border-box;
  max-width: 1500px;
  height: 48px;
  margin-inline: auto;
  padding-inline: clamp(16px, 4vw, 32px);
}

.site-nav a.site-nav-brand {
  display: flex;
  align-items: center;
  gap: 9px;
  flex: none;
  color: #f5f5f7;
  font-size: 15px;
  font-weight: 600;
  letter-spacing: -0.01em;
  text-decoration: none;
  white-space: nowrap;
}

.site-nav-brand svg {
  flex: none;
  width: 22px;
  height: 22px;
}

.site-nav-links {
  display: flex;
  gap: clamp(14px, 2.6vw, 30px);
  margin: 0 0 0 auto;
  padding: 0;
  overflow-x: auto;
  list-style: none;
  font-size: 12px;
  letter-spacing: 0;
  white-space: nowrap;
  scrollbar-width: none;
}

.site-nav-links li {
  flex: none;
}

.site-nav-links a {
  display: block;
  padding-block: 8px;
  white-space: nowrap;
  color: rgba(245, 245, 247, 0.8);
  font-weight: 400;
  text-decoration: none;
}

.site-nav-links a:hover,
.site-nav-links a[aria-current] {
  color: #ffffff;
}

.site-nav-links a[aria-current] {
  box-shadow: inset 0 -1px 0 #c3cf8f;
}

.site-nav a:focus-visible {
  outline: 2px solid #c3cf8f;
  outline-offset: 2px;
}

@media (max-width: 640px) {
  .site-nav-wide {
    display: none;
  }
}

@media (max-width: 420px) {
  .site-nav-brand span {
    display: none;
  }
}
`

  return SiteNav
}) satisfies QuartzComponentConstructor<Options>
