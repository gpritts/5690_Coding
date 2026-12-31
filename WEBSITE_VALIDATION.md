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

## Repository and browser verification

The team logo has been saved in the repository as `assets/team-logo.jpg` and visually
checked in GitHub. The source builder uses that local image. The upload branch contains
all lesson sources, shared layout, assets, build tools, and versioned packages.

GitHub Actions builds and checks pull requests. Only a successful main build can deploy.
See the repository Actions runs for the exact checked commit and deployment result.
Published to https://gpritts.github.io/5690_Coding/ after PR #1 merged.
GitHub Actions run 52879942556 succeeded for commit ed41bd8, including build,
link/package checks, and deployment. The repository logo adds ten links to the
original local count: 289 checked links across ten pages.

Live Chrome verification:
- Desktop homepage styling and team logo visually checked.
- All ten lesson pages load at a 390px viewport without page-wide horizontal overflow.
- Mobile navigation opens and the Tuning link navigates correctly.
- Search for "stops short" returns the relevant troubleshooting and tuning sections.
- Copy button reports success; clipboard contains the exact three starter commands.
- Live page console reported no errors during the final check.
- A returning-browser asset cache mismatch was found and fixed. The builder now
  appends content hashes to CSS, JavaScript, and search URLs. A local regression
  check verified stable hashes for identical builds and changed URLs after CSS edits.
- Versioned download links and archive integrity passed build checks. The browser
  download button was clicked, but automated confirmation of the saved file timed
  out; a completed end-to-end browser download is not claimed.
- Print CSS was reviewed statically; print-preview interaction was not verified.

## Verification limits

No actual VEX SDK compilation or physical robot testing occurred in this website
refresh. The separate validation kit records the original 107 local test-double
assertions. These are not an accuracy guarantee.

The original local Chromium executable was unavailable, so local checks above were
static/build checks. Live browser checks are listed above separately from the original static checks.
