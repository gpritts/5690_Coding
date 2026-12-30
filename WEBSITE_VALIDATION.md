# Website refresh — validation and remaining checks

Prepared December 30, 2026. Website package version: 2026.12.30.

## Implemented

- Ten updated lessons/reference pages using the current drivetrain API.
- Encoder synchronization, responsive output reduction, position/speed settling,
  provisional D values, failure continuation, selector, and Brain test documentation.
- P-only and full P/D/I tuning instructions: short 50% tests, longer 70% starting
  tests, progressively higher useful caps, and full-routine 15-second timing.
- Ordinary VEX motors, correct sensor ports, const inputs, and namespace guidance.
- Blue/white shared theme; team-logo reference; shorter navigation and homepage.
- Consistent lesson goals, filenames, code labels, copy feedback, syntax highlighting,
  mobile menu, keyboard focus/skip link, search, expandable advanced material, print CSS.
- One release/navigation configuration, one layout, and one content fragment per page.
- Dependency-free Python build/check tools and a prepared GitHub Pages workflow.
- Versioned starter/validation downloads; both legacy ZIP names resolve to the current
  starter in generated output. No old object template is advertised as current.

## Passed locally

- Built both `_site/` and root/manual-upload output.
- Checked 10 pages, 279 local links, 65 generated search entries, IDs and anchors,
  active navigation, search labels, image alternative text, resolved fields,
  current version labels, and absence of old free-function syntax in copyable code.
- Inspected 26 copyable code blocks for unresolved fields.
- Verified both ZIP archives, download aliases, and SHA-256 checksums.
- Ran `node --check assets/site.js` successfully (syntax check only).
- Rebuilt identical source: generated files remained byte-for-byte identical.
- In an isolated copy, changing metadata once updated all 10 pages. Editing a
  lesson updated the generated search index automatically.
- Injecting a broken link in an isolated copy caused the deployment checker to fail.
- Compared the delivered starter to the previous drivetrain release: only README.md
  changed. All 18 files remain; control sources, configuration, and build files are
  byte-for-byte unchanged. The supplied validation ZIP is unchanged.

Reproduce normal checks:

    python3 tools/build.py
    python3 tools/check.py _site
    node --check assets/site.js

Node is optional for the extra JavaScript syntax check; the site build uses Python only.

## Not verified / not completed

- No GitHub upload, commit, settings change, workflow run, or live deployment occurred.
  Automatic approval review denied GitHub browser access because the workspace was
  out of credits. This was not a determination that the update was unsafe.
- The original team-logo image could not be downloaded locally. Its supplied Drive
  image was visually reviewed in an earlier turn. The package currently references a
  Drive thumbnail URL, which has NOT been verified to load publicly. A failed load
  falls back to a 5690 text badge. Use a local copy for dependable/offline display.
- Desktop/mobile rendering, keyboard interaction, search interaction, clipboard behavior,
  print output, and visual accessibility have NOT been tested in a running browser.
  The local Chromium launcher was present but its executable was missing. Do not
  describe syntax/static checks as browser tests.
- GitHub Actions configuration has been prepared but not executed. The previously
  inspected Pages source was main/root; the automatic source-build option requires
  switching that setting to GitHub Actions. PUBLISH.md also describes manual hosting.
- No actual VEX SDK compilation or physical robot testing occurred in this refresh.
  The separate validation kit records the original 107 local test-double assertions.
  Those remain simulation/test-double evidence, not an accuracy guarantee.

## Before finishing publication

1. Restore GitHub access and inspect the current repository for changes since review.
2. Save the original team image to assets/team-logo.jpg; update site.json and rebuild.
3. Preview and exercise desktop/mobile, keyboard, copy, search, expanded sections, print.
4. Upload/commit the complete source and packages using the selected hosting mode.
5. Confirm the deployed version and download the current starter from the live site.
