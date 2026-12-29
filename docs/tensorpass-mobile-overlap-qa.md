# TensorPass mobile overlap — QA case study

**Tester:** Ifeanyi Ndibe  
**Date:** 29 December 2026  
**Site:** https://tensorpass.app  
**Related issue:** https://github.com/tensorpass/aiconnect/issues/1993  
**Device:** iPhone  
**Browser:** Google Chrome on iOS  
**Test type:** Manual mobile UI testing

## Objective
Reproduce the reported overlap of the floating “Ask TensorPass” button with mobile page content.

## Steps
1. Open https://tensorpass.app in Chrome on the iPhone.
2. Scroll to the “How it works” section.
3. Continue through sections 02 and 03.
4. Observe the floating button in relation to text and illustrations.

## Expected result
The floating button should remain usable without obscuring important text or illustrations while scrolling.

## Actual result
The floating “Ask TensorPass” button remained fixed near the bottom-right of the viewport. In the observed test it overlapped paragraph text in section 02 (“Answers run on their own AI account”) and part of the illustration below section 03 (“The visitor’s wallet stores the keys”).

**Result: Failed — overlap reproduced on iPhone using Chrome on iOS.**

This adds a Chrome-on-iOS reproduction to the existing report, which describes Safari on iOS.

## Evidence and limitations
Two screenshots were captured during the test: one showing text overlap in section 02 and another showing illustration overlap below section 03. They remain in the original ChatGPT conversation and have not yet been uploaded to this repository.

The exact iOS version, Chrome version and viewport dimensions were not recorded. This was a manual check on one iPhone; other devices and browsers were not tested. No TensorPass source code was changed, and no fix was attempted. A comment was prepared for issue #1993 but GitHub rejected the posting attempt with a 403 permission error; therefore no comment was posted.

## Follow-up
- Record exact device, OS, browser version and viewport on a repeat test.
- Compare the same steps in Safari on iOS.
- Check for obstruction of interactive elements as well as text and illustrations.
- Retest after a maintainer-provided fix.

**Scope statement:** This case study documents an independent manual QA observation. It does not claim that issue #1993 has been fixed, that a contribution has been accepted, or that a pull request has been merged.
