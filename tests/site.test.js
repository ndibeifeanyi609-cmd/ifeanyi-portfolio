const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");

const html = fs.readFileSync("index.html", "utf8");
const css = fs.readFileSync("src/style.css", "utf8");
const script = fs.readFileSync("src/script.js", "utf8");

test("homepage has a title and responsive viewport", () => {
  assert.match(html, /<title>Ifeanyi Ndibe/);
  assert.match(html, /name="viewport"/);
});

test("portfolio includes the expected project concepts", () => {
  for (const name of ["ChatTBM", "IFYZ LIMITED", "Naija Bowl Kitchen"]) {
    assert.ok(html.includes(name), `Missing project: ${name}`);
  }
  assert.match(html, /Fictional concept/);
});

test("homepage links its stylesheet and script", () => {
  assert.ok(html.includes('href="src/style.css"'));
  assert.match(html, /src="src\/script\.js"/);
  assert.ok(css.includes("@media"));
  assert.ok(script.includes("addEventListener"));
});