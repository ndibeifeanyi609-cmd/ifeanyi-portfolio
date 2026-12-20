const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");

const html = fs.readFileSync("index.html", "utf8");
const css = fs.readFileSync("src/style.css", "utf8");
const script = fs.readFileSync("src/script.js", "utf8");
const caseStudies = fs.readFileSync("qa-case-studies.html", "utf8");
const defectReport = fs.readFileSync("qa-bug-report.html", "utf8");
const executionReport = fs.readFileSync("qa-test-execution.html", "utf8");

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
  for (const id of ["oauth-investigation", "database-investigation", "tls-investigation", "tester-feedback", "ci-regression", "python-pytest"]) {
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
    "GitHub Actions Portfolio CI run #227",
    "Portfolio CI run #224", "129 tests", "100% statement coverage", "100% branch coverage",
    "118 statements", "40 branches", "five portfolio Python modules", "not ChatTBM application coverage"
  ]) {
    assert.ok(caseStudies.includes(phrase), `Missing investigation detail: ${phrase}`);
  }
  assert.ok(caseStudies.includes("preflight refusals were not bypassed or described as passes"));
  for (const phrase of [
    "Portfolio regression test source", "Portfolio CI run #227",
    "Test-file change history", "portfolio website content",
    "not a link to the original failed check", "original failed-run identifier is not included"
  ]) assert.ok(caseStudies.includes(phrase), `Missing Case 05 evidence detail: ${phrase}`);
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

const testPlan = fs.readFileSync("qa-test-plan.html", "utf8");

test("QA test design page separates recorded outcomes from proposed checks", () => {
  for (const id of ["AUTH-001", "DB-001", "DB-002", "TLS-001", "UAT-001", "WEB-CI-001", "AUTH-002", "AUTH-003"]) {
    assert.ok(testPlan.includes(id), `Missing test case: ${id}`);
  }
  for (const phrase of [
    "Passed on retest",
    "Finding remains open",
    "Diagnostic confirmed",
    "Preflight not cleared",
    "Feedback collected",
    "Passed",
    "Planned · Not run",
    "Expected:",
    "Observed:",
    "same approved isolated copy",
    "No secrets, database URLs or personal tester responses",
    "56f6d50",
    "WEB-PUB-001",
    "Pages build and deployment run #47"
  ]) {
    assert.ok(testPlan.includes(phrase), `Missing QA evidence boundary: ${phrase}`);
  }
  assert.match(html, /qa-test-plan\.html/);
  assert.match(caseStudies, /qa-test-plan\.html/);
});


test("sample QA defect report is evidence-based and linked from the portfolio", () => {
  for (const phrase of [
    "DB-DEF-001",
    "Open · Unresolved",
    "chattbm_password_reset_tokens",
    "chattbm_auth_rate_limits",
    "Steps to reproduce",
    "Expected result",
    "Actual result",
    "Severity:</b> Not assigned",
    "Priority:</b> Not assigned",
    "Retest status:</b> Not retested",
    "remediation not confirmed",
    "read-only",
    "not a production incident"
  ]) {
    assert.ok(defectReport.includes(phrase), `Missing defect-report detail: ${phrase}`);
  }
  assert.match(html, /qa-bug-report\.html/);
  assert.match(testPlan, /qa-bug-report\.html/);
});


test("QA execution report records evidence-based outcomes and current CI and Pages runs", () => {
  for (const phrase of [
    "QA test execution report", "Evidence snapshot: 20 December 2026",
    "AUTH-001", "Passed on retest", "DB-001", "Failed · Finding open",
    "DB-002", "Diagnostic confirmed", "TLS-001", "Blocked · Preflight not cleared",
    "UAT-001", "Qualitative feedback collected", "WEB-CI-001",
    "Latest run #224", "WEB-PUB-001", "Latest run #102",
    "e58a1f3766b4effa15b3713f2ff9b614599e9ad4", "AUTH-002", "Not executed",
    "This report summarises recorded evidence; it does not claim a new test run",
    "Portfolio CI #224", "Pages deployment run #102", "129 passed in 0.35 seconds",
    "100% statement coverage", "100% branch coverage", "DEP0169"
  ]) assert.ok(executionReport.includes(phrase), `Missing execution-report detail: ${phrase}`);
  assert.match(html, /qa-test-execution\.html/);
  assert.match(testPlan, /qa-test-execution\.html/);
  assert.match(defectReport, /qa-test-execution\.html/);
});
