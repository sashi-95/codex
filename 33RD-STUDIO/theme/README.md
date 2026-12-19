# thirtythird — Ghost theme for 33RD

Source of the 33RD Ghost theme. Ghost 5 or 6.

- Build a release zip: `npm run zip` (writes `../releases/thirtythird-<version>.zip`)
- Validate: `npx gscan .`
- Routes: upload `routes.yaml` in Ghost Admin, Settings, Labs, Routes.
- Templates: `custom-film.hbs` (posts tagged `#film`); `page-the-33rd-society.hbs` and `page-private-sessions.hbs`
  apply automatically by page slug.
- v0.2 homepage copy lives in Ghost, not in templates:
  - Theme settings: `hero_kicker`, `hero_byline`, `hero_intro`, `current_issue_label`, `issue_note`, `footer_line`.
  - Current issue: the featured post (or the newest post), with its custom excerpt and primary tag.
  - Journal threads: tags `intelligence-brief`, `consciousness-symbols`, `film-studies` and their descriptions.
  - Society: page `the-33rd-society` (title, excerpt) and Ghost tiers. Sign-up links appear only when paid members are enabled.
  - Collaborations and Private: pages `collaborations` and `private-sessions` (title, excerpt).
- Internal tags used: `#film`, `#in-production`, `#gallery`.

See `../docs/operations/deployment_guide.md` and `rollback_guide.md`.
