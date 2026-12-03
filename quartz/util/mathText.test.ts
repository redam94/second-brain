import test, { describe } from "node:test"
import assert from "node:assert"
import { h } from "hastscript"
import { textWithMath } from "./mathText"

describe("textWithMath", () => {
  test("plain text is concatenated as hast-util-to-string does", () => {
    const tree = h(null, [h("p", ["For ", h("em", "each"), " unit"]), h("p", "Done.")])
    assert.strictEqual(textWithMath(tree), "For each unitDone.")
  })

  test("inline math keeps its TeX between single dollars", () => {
    const tree = h("p", [
      "treatment ",
      h("code", { className: ["language-math", "math-inline"] }, "D_i \\in \\{0, 1\\}"),
      ":",
    ])
    assert.strictEqual(textWithMath(tree), "treatment $D_i \\in \\{0, 1\\}$:")
  })

  test("display math keeps its TeX between double dollars on its own line", () => {
    const tree = h(null, [
      h("p", "The outcome:"),
      h("pre", [h("code", { className: ["language-math", "math-display"] }, "Y_i = Y_{0i}")]),
      h("p", "Next."),
    ])
    assert.strictEqual(textWithMath(tree), "The outcome:\n$$Y_i = Y_{0i}$$\nNext.")
  })

  test("already rendered KaTeX contributes its TeX annotation once", () => {
    const rendered = h("span", { className: ["katex"] }, [
      h("span", { className: ["katex-mathml"] }, [
        h("math", [h("semantics", [h("mrow", "x2"), h("annotation", { encoding: "application/x-tex" }, "x^2")])]),
      ]),
      h("span", { className: ["katex-html"] }, "x2"),
    ])
    assert.strictEqual(textWithMath(h("p", ["Let ", rendered, "."])), "Let $x^2$.")
  })

  test("ordinary code is left as text", () => {
    assert.strictEqual(textWithMath(h("p", [h("code", "a_b")])), "a_b")
  })
})
