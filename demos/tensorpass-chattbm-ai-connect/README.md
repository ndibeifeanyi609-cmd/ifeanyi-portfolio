# ChatTBM Help Assistant — TensorPass AI Connect demo

A standalone, mobile-friendly demonstration of the TensorPass AI Connect Web Component embedded in a ChatTBM-style help page.

## What it demonstrates

- Loading the published `@tensorpass/aiconnect-elements` browser bundle from jsDelivr.
- Embedding the `<aiconnect-chat>` element in a plain HTML page.
- Configuring a focused assistant with a system instruction and suggested prompts.
- Responsive layout and accessible page structure.
- Honest support boundaries: the demo does not claim access to accounts, private data, or unverified product policies.

## Run locally

Serve this folder with any static HTTP server. For example, with Node.js:

```bash
npx serve .
```

Open the local URL in a browser. For an authenticated AI Connect test, make a temporary local-only edit to `index.html`: add `site-key="YOUR_EXISTING_PUBLIC_KEY"` to the `<aiconnect-chat>` element, replacing the placeholder with the public key issued for `chattbm.com`. TensorPass documents that a site's key also works from `http://localhost` and `http://127.0.0.1` at any port. Do not commit this local edit, paste the key into an issue or PR, or deploy it to another domain. The demo remains isolated; this does not add AI Connect to ChatTBM. Connect using a supported AI account / AI Wallet flow offered by the component. A browser session without the wallet may offer another sign-in path depending on the current AI Connect service. The existing key identifies `chattbm.com`; it does not make this portfolio demo a separate Explore listing.

## Important limitations

This is a front-end integration demonstration. It does not connect to a live ChatTBM backend, database, authentication system, or customer records. It does not include an MCP server or claim live retrieval of ChatTBM documentation. The assistant's product knowledge is limited to the instruction embedded in the page. Confirm current AI Connect sign-in and browser requirements against the official documentation before presenting it as a production integration.

## QA checklist

| ID | Test | Expected result |
| --- | --- | --- |
| UI-01 | Open the page on desktop | Header, intro, chat panel and topic cards render without horizontal overflow. |
| UI-02 | Open the page on a narrow mobile viewport | Content stacks, remains readable and has no horizontal scrolling. |
| UI-03 | Check page semantics | One primary heading, labelled chat section and labelled topic section are present. |
| AI-01 | Ask what ChatTBM can help create | Assistant describes only the capabilities in its system instruction. |
| AI-02 | Ask for an unconfirmed price | Assistant says it does not have confirmed pricing rather than inventing a figure. |
| AI-03 | Ask it to inspect an account | Assistant does not claim account access or private-data access. |
| AI-04 | Use a suggested prompt | Suggested prompt is available and can be selected in the chat UI. |
| EXT-01 | Block the AI Connect CDN | Page content remains readable and the missing chat dependency is identifiable. |

## References

- [TensorPass AI Connect](https://github.com/tensorpass/aiconnect)
- [Web Components guide](https://tensorpass.app/docs/modules/web-components)
- [Official plain HTML example](https://github.com/tensorpass/aiconnect/tree/main/examples/web-components)
