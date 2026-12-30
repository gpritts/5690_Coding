# Publish and maintain the 5690 guide

## Current delivery status

The website files are prepared locally. They have NOT been uploaded, committed, or
deployed. GitHub browser access was rejected by automatic approval review because
the workspace was out of credits. No repository settings were changed.

The supplied logo was visually reviewed but its original image bytes could not be
retrieved. The guide references a Drive thumbnail with a text fallback. Before final
publication, copy the supplied original to assets/team-logo.jpg, update the logo path
in site.json, and rebuild for reliable offline/public logo display.

## Recommended: automatically build from source

1. Upload the CONTENTS of this folder to the root of gpritts/5690_Coding. Preserve
   directories, including .github/workflows; do not upload the ZIP as the website.
2. Set Settings → Pages → Source to GitHub Actions. The old setting was main / root.
3. Open Actions → Build and publish guide and run the workflow if needed.
4. It builds from content/, checks the output, and deploys _site/. A failed check
   prevents deployment. It does not alter the robot code or push generated files.
5. Verify https://gpritts.github.io/5690_Coding/ and download the current starter.

Future lesson edits require changing only content/<page>.html and committing.
Future release metadata lives in site.json. The shared template controls every page.
No API keys, package installation, or theme configuration are required.

## Alternative: retain existing main / root publishing

Run:

    python3 tools/build.py --output .
    python3 tools/check.py .

Upload generated root HTML, assets, and downloads together. If retaining this mode,
do not install the automatic Pages workflow. Source-only edits will not update the
root pages until the builder is run again.

The included root pages are already built for manual upload. Both old unversioned
ZIP paths are updated aliases to the same current beginner starter; upload downloads/
as a whole so obsolete direct links do not keep serving old packages.

## Review before publishing

- Read WEBSITE_VALIDATION.md for what was actually checked.
- Match site.json version/status to the ZIP and release notes.
- Keep the selected hosting mode consistent with the workflow instructions.
- Preview desktop and phone, copy code, search, print, and download the starter.
- Confirm real hardware settings before running a downloaded robot project.

Git history can restore previous website content. Keep a backup of the actual robot
project before migrating its code. Website and robot validation are separate tasks.
