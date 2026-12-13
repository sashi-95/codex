# Deployment guide — thirtythird theme
Requires founder approval for each step marked **[approval]**. Everything else is reversible.

## 0. Before
- Run `backup_procedure.md`. Note the current active theme name.
- Confirm the site is still in private / pre-launch mode (Settings > General > Make this site private).
- Optional local preview first: see "Local preview" below.

## 1. Build
```bash
cd 33RD-STUDIO/theme && npx gscan . && npm run zip
```
Output: `33RD-STUDIO/releases/thirtythird-<version>.zip`. GScan must report "compatible with Ghost 6.x".

## 2. Upload
Either Ghost Admin > Settings > Design > Change theme > Upload theme, or from your computer:
```bash
export GHOST_URL=https://33rd.ghost.io
export GHOST_ADMIN_API_KEY=...   # custom integration key; keep in a git-ignored .env
python3 33RD-STUDIO/04_AUTOMATION/site/deploy_theme.py 33RD-STUDIO/releases/thirtythird-0.1.0.zip
```
The theme is installed under its versioned name (`thirtythird-0.1.0`). Uploading does not change the site.

## 3. Activate (site still private)
Settings > Design > Change theme > `thirtythird-0.1.0` > Activate (or add `--activate` to the script).

## 4. Routes
Settings > Labs > Routes > Upload `33RD-STUDIO/theme/routes.yaml`. Posts move to `/journal/{slug}/` and films to
`/films/{slug}/`. If any post was ever public under `/{slug}/`, add redirects (Labs > Redirects), e.g.
`{"from": "^/the-weight-of-33/$", "to": "/films/the-weight-of-33/", "permanent": true}`.

## 5. Settings
- Navigation: Journal `/journal/`, Films `/films/`, Society `/society/`, Private `/private/`, About `/about/`.
- Design > Theme settings: hero kicker, byline, intro, current issue label, issue note, footer line, hero focus, Show Society, Show Private Sessions.
- Content mapping before activation: `04_AUTOMATION/site/migration_map.json` (approval 33-A-010).
- Brand: cover image = the white forest master (≥ 2400 px), accent colour #8A1824.
- Code injection: remove old site-wide CSS from the earlier design after backing it up (it may fight the theme).

## 6. Content
- Pages: `about` (default template), `society` (template Society), `private` (template Private).
- The Weight of 33: tags `Symbolism`, `#film`, `#in-production`, `#ep001`; template Film.
- Tag every journal post with its section as the first tag.

## 7. Verify on the private site
Run the QA suite against the live URL from your computer (it refuses non-local URLs by default; edit the guard
consciously or use the checklist in `docs/qa/qa_report.md`): 7 viewports, links, paywall, keyboard, copy rules.

## 8. **[approval]** Launch
Turn off private mode. Connect Stripe live and enable paid sign-up only after the membership launch checklist passes.
Sending the first newsletter is a separate approval.

## Local preview (any machine with Node 22)
```bash
npm pack ghost@6 && tar xzf ghost-*.tgz && cd package
npm install --omit=dev --legacy-peer-deps
# config.development.json: url http://localhost:2368, database better-sqlite3
NODE_ENV=development node index.js &
python3 ../33RD-STUDIO/04_AUTOMATION/site/local_preview_setup.py ../33RD-STUDIO/releases/thirtythird-0.1.0.zip ../33RD-STUDIO/theme/routes.yaml
cd ../33RD-STUDIO/tests && npm install && node qa.js
```
