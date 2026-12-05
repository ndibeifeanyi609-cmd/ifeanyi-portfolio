const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");

const html = fs.readFileSync("index.html", "utf8");
const css = fs.readFileSync("src/style.css", "utf8");
const script = fs.readFileSync("src/script.js", "utf8");

test("homepage has metadata, a title and responsive viewport", () => {
  assert.match(html, /<title>Ifeanyi Ndibe/);
  assert.match(html, /name="viewport"/);
  assert.match(html, /name="description"/);
  assert.match(html, /property="og:title"/);
});

test("portfolio presents the founder and product-building experience accurately", () => {
  for (const phrase of ["Ifeanyi Ndibe", "founder of ChatTBM", "software testing", "staging"]) {
    assert.ok(html.toLowerCase().includes(phrase.toLowerCase()), `Missing portfolio detail: ${phrase}`);
  }
});

test("portfolio includes all featured projects and labels concept work", () => {
  for (const name of ["ChatTBM", "IFYZ LIMITED", "Naija Bowl Kitchen"]) {
    assert.ok(html.includes(name), `Missing project: ${name}`);
  }
  assert.match(html, /Fictional concept/);
  assert.match(html, /Brand identity concept/);
});

test("project preview and case-study assets are linked", () => {
  for (const asset of ["chattbm-preview.svg", "chattbm-portfolio-case-study.pdf", "ifyz-brand-cover.png", "ifyz-brand-identity.pdf.pdf", "ifyz-website-preview.png", "naija-bowl-kitchen-preview.png.jpg"]) {
    assert.ok(html.includes(asset), `Missing project asset reference: ${asset}`);
  }
});

test("homepage links its stylesheet and script and supports mobile navigation", () => {
  assert.ok(html.includes('href="src/style.css"'));
  assert.match(html, /src="src\/script\.js"/);
  assert.match(html, /aria-controls="navigation"/);
  assert.ok(css.includes("@media"));
  assert.ok(script.includes("addEventListener"));
  assert.ok(script.includes("Escape"));
});