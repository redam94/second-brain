import test, { describe } from "node:test"
import assert from "node:assert"
import { createRequire } from "node:module"

// The 3D graph page's shared data module is a plain browser script that also exports for Node.
const GraphData = createRequire(import.meta.url)("../static/graph3d/graph-data.js")

describe("GraphData.segments", () => {
  test("plain text is one segment with entities decoded", () => {
    assert.deepStrictEqual(GraphData.segments("a &lt; b &amp; c &#39;d&#39;"), [{ text: "a < b & c 'd'" }])
  })

  test("inline and display math become math segments", () => {
    assert.deepStrictEqual(GraphData.segments("treatment $D_i \\in \\{0, 1\\}$: then $$Y_i = Y_{0i}$$ holds"), [
      { text: "treatment " },
      { tex: "D_i \\in \\{0, 1\\}", display: false },
      { text: ": then " },
      { tex: "Y_i = Y_{0i}", display: true },
      { text: " holds" },
    ])
  })

  test("entities inside math are decoded before rendering", () => {
    assert.deepStrictEqual(GraphData.segments("$a &lt; b$"), [{ tex: "a < b", display: false }])
  })

  test("prices are not mistaken for math", () => {
    for (const text of ["costs $50 per unit and $60 later", "between $5-$10 each", "a single $ sign"]) {
      assert.deepStrictEqual(GraphData.segments(text), [{ text }])
    }
  })

  test("a formula cut off by the excerpt length is dropped, not shown as source", () => {
    assert.deepStrictEqual(GraphData.segments("the outcome $Y_{0"), [{ text: "the outcome…" }])
    assert.deepStrictEqual(GraphData.segments("so $x$ and $$\\frac{a}{"), [
      { text: "so " },
      { tex: "x", display: false },
      { text: " and…" },
    ])
  })

  test("empty input gives no segments", () => {
    assert.deepStrictEqual(GraphData.segments(""), [])
    assert.deepStrictEqual(GraphData.segments(undefined), [])
  })
})
