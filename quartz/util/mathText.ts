import { Element, Nodes } from "hast"

const classNames = (node: Element): string[] => {
  const value = node.properties?.className
  if (Array.isArray(value)) return value.map(String)
  return typeof value === "string" ? value.split(/\s+/) : []
}

function plain(node: Nodes): string {
  if (node.type === "text") return node.value
  return "children" in node ? node.children.map((child) => plain(child as Nodes)).join("") : ""
}

/** The TeX source KaTeX keeps in its MathML annotation, when the math is already rendered. */
function annotation(node: Nodes): string | undefined {
  if (node.type !== "element") return undefined
  if (node.tagName === "annotation") return plain(node)
  for (const child of node.children) {
    const found = annotation(child as Nodes)
    if (found !== undefined) return found
  }
  return undefined
}

/**
 * The text of a tree, as hast-util-to-string gives it, except that math keeps
 * its TeX source between dollar signs: `$...$` inline, `$$...$$` on its own
 * line for display math. Without the delimiters the indexed text of a note
 * holds bare TeX that no reader of the index can tell apart from prose.
 */
export function textWithMath(node: Nodes): string {
  if (node.type === "text") return node.value
  if (node.type !== "element" && node.type !== "root") return ""
  if (node.type === "element") {
    const classes = classNames(node)
    if (classes.includes("math-display")) return `\n$$${plain(node).trim()}$$\n`
    if (classes.includes("math-inline")) return `$${plain(node).trim()}$`
    if (classes.includes("katex-display") || classes.includes("katex")) {
      const tex = annotation(node)
      if (tex !== undefined) {
        return classes.includes("katex-display") ? `\n$$${tex.trim()}$$\n` : `$${tex.trim()}$`
      }
    }
  }
  return node.children.map((child) => textWithMath(child as Nodes)).join("")
}
