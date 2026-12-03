import { QuartzConfig } from "./quartz/cfg"
import * as Plugin from "./quartz/plugins"

/**
 * Quartz 4 Configuration
 *
 * See https://quartz.jzhao.xyz/configuration for more information.
 */
const config: QuartzConfig = {
  configuration: {
    pageTitle: "Second Brain",
    pageTitleSuffix: "",
    enableSPA: true,
    enablePopovers: true,
    analytics: null,
    locale: "en-US",
    baseUrl: "redam94.github.io/second-brain",
    ignorePatterns: ["private", "templates", ".obsidian", "Dream", ".claude", "node_modules", "quartz", "Clippings", "**/raw"],
    defaultDateType: "modified",
    // House style shared with redam94.github.io and its project sites: white and
    // mist surfaces, near-black ink, one olive accent. The font names below are the
    // web-font fallbacks (and what the social images use); custom.scss puts the
    // system fonts ahead of them.
    theme: {
      fontOrigin: "googleFonts",
      cdnCaching: true,
      typography: {
        header: { name: "Inter", weights: [400, 500, 600] },
        body: { name: "Inter", weights: [400, 500, 600], includeItalic: true },
        code: "JetBrains Mono",
      },
      colors: {
        lightMode: {
          light: "#ffffff",       // paper
          lightgray: "#e8e8ed",   // hairlines and quiet fills
          gray: "#6e6e73",        // secondary text
          darkgray: "#1d1d1f",    // body text
          dark: "#1d1d1f",        // headings
          secondary: "#606d3d",   // olive: links and the active state
          tertiary: "#4a5532",    // deep olive: hover
          highlight: "rgba(96, 109, 61, 0.1)",
          textHighlight: "#c3cf8f88",
        },
        darkMode: {
          light: "#000000",
          lightgray: "#2a2a2d",
          gray: "#a1a1a6",
          darkgray: "#f5f5f7",
          dark: "#f5f5f7",
          secondary: "#c3cf8f",   // bright olive
          tertiary: "#dbe3b6",
          highlight: "rgba(195, 207, 143, 0.14)",
          textHighlight: "#c3cf8f55",
        },
      },
    },
  },
  plugins: {
    transformers: [
      Plugin.FrontMatter(),
      Plugin.CreatedModifiedDate({
        priority: ["frontmatter", "git", "filesystem"],
      }),
      Plugin.SyntaxHighlighting({
        theme: {
          light: "github-light",
          dark: "github-dark",
        },
        keepBackground: false,
      }),
      Plugin.ObsidianFlavoredMarkdown({ enableInHtmlEmbed: false }),
      Plugin.GitHubFlavoredMarkdown(),
      Plugin.TableOfContents(),
      Plugin.CrawlLinks({ markdownLinkResolution: "shortest" }),
      Plugin.Description(),
      Plugin.Latex({ renderEngine: "katex" }),
    ],
    filters: [Plugin.RemoveDrafts()],
    emitters: [
      Plugin.AliasRedirects(),
      Plugin.ComponentResources(),
      Plugin.ContentPage(),
      Plugin.FolderPage(),
      Plugin.TagPage(),
      Plugin.ContentIndex({
        enableSiteMap: true,
        enableRSS: true,
      }),
      Plugin.LLMs({
        description:
          "A structured knowledge base covering Bayesian statistics and applied Bayesian model families, econometrics, causal inference and causal discovery, market response modeling, Bayesian experimental design, evidence synthesis and privacy, model validation and interpretability, machine learning and AI, probabilistic numerics, and agent-based modeling.",
      }),
      Plugin.Assets(),
      Plugin.Static(),
      Plugin.Favicon(),
      Plugin.NotFoundPage(),
      // Comment out CustomOgImages to speed up build time
      Plugin.CustomOgImages(),
    ],
  },
}

export default config
