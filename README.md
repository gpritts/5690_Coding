# 5690 Robotics Coding Guide

Student-facing documentation for Bishop Chatard High School Robotics.
The team logo, not the school crest, is the branding reference.

## Edit once, update everywhere

| Work | Source |
| --- | --- |
| Lesson text and examples | `content/<page>.html` |
| Version, date, testing status, download filenames, navigation | `site.json` |
| Header/footer and page structure | `templates/page.html` |
| Color, layout, phone and print styles | `assets/style.css` |
| Menu, copy feedback, search, highlighting | `assets/site.js` |
| Versioned robot and validation ZIPs | `packages/` |

Use the GitHub editor for small wording changes. Lesson files are short HTML
fragments, with no repeated navigation or layout. Keep their tags and edit the text.
Copy an existing labeled code block for a new example. Escape `<` and `&` inside code
as `&lt;` and `&amp;`. Every second-level heading needs a unique `id` for deep links.
Search indexes and table-of-contents links are generated automatically.

Do not edit generated root `.html` files or `assets/search-index.js` directly.
No Python/build step is added to the student's robot project.

## Build and check

Python 3.9+; no third-party dependencies:

```sh
python3 tools/build.py
python3 tools/check.py _site
```

Output goes to `_site/`. Open `_site/index.html` for an offline preview (the remote
logo needs internet access). For a web preview: `python3 -m http.server 8000 --directory _site`.
To refresh the included HTML for root/branch hosting:

```sh
python3 tools/build.py --output .
python3 tools/check.py .
```

## Release checklist

1. Add versioned project and validation ZIPs to `packages/`.
2. Update `site.json`. Keep old versioned packages if you want an archive.
3. Update affected lessons, `content/releases.html`, and README/EXAMPLES inside the project.
4. Build/check. Check current download and migration instructions.
5. Preview desktop/mobile, keyboard, search, copy, and print.
6. Commit and confirm the deployed version and downloaded ZIP.

The builder updates both legacy unversioned download names to the current starter.
They are compatibility aliases, not separate current templates. Keep a versioned
filename for each real release. Do not label simulated tests as SDK or robot tests.

## Hosting

See PUBLISH.md. The included GitHub Actions workflow builds/checks and deploys without
committing generated files back to main. Use Pages source **GitHub Actions** for that
workflow. Branch/root deployment remains possible using the generated root pages.

## Logo availability

The user supplied the original at:
https://drive.google.com/file/d/1MDlGYP0TRBj07zUmhPOaZxSaanwkFkgt/view

The image was visually reviewed earlier, but its original bytes could not be downloaded
for this package. `site.json` uses a Drive thumbnail URL provisionally. Availability of
that thumbnail has not been verified; failure shows a simple 5690 text badge, not a
replacement logo. For reliable hosting, save the original as `assets/team-logo.jpg`,
change `logo` in `site.json` to that path, and rebuild. Do not trace or redraw the logo.

## Release status

Website package: 2026.12.30. Control-code baseline: the December 30 drivetrain release.
Only the student ZIP's Markdown documentation changed in this website refresh.
Actual VEX SDK and robot tests remain pending. See WEBSITE_VALIDATION.md for website
checks and the separate validation kit for original control-code tests.
