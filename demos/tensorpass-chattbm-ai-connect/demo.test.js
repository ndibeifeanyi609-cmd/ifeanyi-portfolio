import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const html = await readFile(new URL("./index.html", import.meta.url), "utf8");
const readme = await readFile(new URL("./README.md", import.meta.url), "utf8");

test("page declares a responsive viewport and document language", () => {
  assert.match(html, /<html lang="en">/);
  assert.match(html, /<meta name="viewport" content="width=device-width, initial-scale=1">/);
});

test("page loads the TensorPass AI Connect web component", () => {
  assert.match(html, /@tensorpass\/aiconnect-elements@0\.1/);
  assert.match(html, /<aiconnect-chat\b/);
  assert.match(html, /variant="inline"/);
});

test("chat has a heading, suggested prompts, and a safety-conscious system instruction", () => {
  assert.match(html, /heading="Ask ChatTBM"/);
  assert.match(html, /suggestions='/);
  assert.match(html, /Never claim to access accounts, perform actions, or know private user data/);
  assert.match(html, /do not have confirmed information/);
});

test("page identifies itself as a demonstration, not the live service", () => {
  assert.match(html, /not the live ChatTBM service/i);
  assert.match(readme, /does not connect to a live ChatTBM backend/i);
});

test("README documents the QA checklist and known integration limits", () => {
  assert.match(readme, /## QA checklist/);
  assert.match(readme, /does not include an MCP server/i);
});
