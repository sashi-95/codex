# thirtythird — Ghost theme for 33RD

Source of the 33RD Ghost theme. Ghost 5 or 6.

- Build a release zip: `npm run zip` (writes `../releases/thirtythird-<version>.zip`)
- Validate: `npx gscan .`
- Routes: upload `routes.yaml` in Ghost Admin, Settings, Labs, Routes.
- Custom templates: `custom-film.hbs` (posts tagged `#film`), `custom-society.hbs`, `custom-private.hbs`.
- Internal tags used: `#film`, `#in-production`, `#gallery`. Public tag `intelligence-brief` drives the homepage brief.

See `../docs/operations/deployment_guide.md` and `rollback_guide.md`.
