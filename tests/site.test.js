const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");

const html = fs.readFileSync("index.html", "utf8");
const css = fs.readFileSync("src/style.css", "utf8");
const script = fs.readFileSync("src/script.js", "utf8");
const caseStudies = fs.readFileSync("qa-case-studies.html", "utf8");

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

test("QA experience section is linked, evidence-based and responsive", () => {
  assert.match(html, /<a href="#qa">QA experience<\/a>/);
  assert.match(html, /<section id="qa" class="qa-section">/);
  for (const phrase of [
    "Google OAuth sign-in validation",
    "Read-only database and schema checks",
    "TLS and staging connection diagnostics",
    "Private tester feedback",
    "Backend checks and technical investigation",
    "GitHub review and change validation",
    "five private testers"
  ]) {
    assert.ok(html.includes(phrase), `Missing QA evidence: ${phrase}`);
  }
  assert.match(html, /not a claim of formal QA employment or a production release/);
  assert.ok(css.includes(".qa-section"));
  assert.ok(css.includes(".qa-cases"));
  assert.ok(css.includes("@media(max-width:760px)"));
});


test("professional profile clearly prioritises QA and presents project experience honestly", () => {
  assert.match(html, /<a href="#profile">Professional profile<\/a>/);
  assert.match(html, /<section id="profile" class="profile-section">/);
  assert.match(html, /Software Testing &amp; QA/);
  assert.match(html, /Junior QA Tester/);
  assert.match(html, /Technical Support/);
  assert.match(html, /Junior Technical Support Specialist/);
  assert.match(html, /developers, QA testers and designers/);
  assert.match(html, /not represent prior formal employment as a QA engineer or technical support specialist/);
  assert.ok(css.includes(".profile-section"));
  assert.ok(css.includes(".profile-grid"));
});


test("QA case studies document investigation steps, expected and actual results", () => {
  for (const id of ["oauth-investigation", "database-investigation", "tls-investigation", "tester-feedback", "ci-regression"]) {
    assert.ok(caseStudies.includes('id="' + id + '"'), `Missing case study: ${id}`);
  }
  for (const phrase of [
    "401 invalid_client",
    "Expected result",
    "Actual result",
    "004_password_reset_tokens.sql",
    "005_auth_rate_limits.sql",
    "sslmode=require",
    "five private testers",
    "GitHub Actions Node.js 20 check"
  ]) {
    assert.ok(caseStudies.includes(phrase), `Missing investigation detail: ${phrase}`);
  }
  assert.ok(caseStudies.includes("preflight refusals were not bypassed or described as passes"));
  assert.ok(caseStudies.includes("not presented as statistically representative results"));
  for (const phrase of [
    "TLS handshake",
    "STAGING_COPY_READONLY_DATABASE_URL",
    "chattbm_staging_isolated_ahbd",
    "staging_readonly",
    "readOnly: true",
    "both complete against the same approved isolated copy"
  ]) {
    assert.ok(caseStudies.includes(phrase), `Missing TLS investigation detail: ${phrase}`);
  }
});
