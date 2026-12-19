# Backup procedure (run before any live change)
Run from the founder's computer, signed in to https://33rd.ghost.io/ghost/. Store files outside git, e.g.
`~/33RD-backups/YYYY-MM-DD/`. Never commit them: member exports contain personal data.

1. **Content**: Settings > Advanced > Import/Export > Export content (JSON: posts, pages, tags, settings).
2. **Members**: Members > ⋯ > Export all members (CSV). Personal data; encrypted disk only.
3. **Theme**: Settings > Design > Change theme > Installed > current theme ⋯ > Download. Note its exact name.
4. **Routes**: Settings > Labs > Routes > Download current routes.yaml.
5. **Redirects**: Settings > Labs > Redirects > Download.
6. **Code injection**: Settings > Code injection; copy Site header and footer into `code-injection.txt`.
7. **Navigation and design settings**: screenshot Settings > Navigation, Design (brand, cover image, accent).
8. **Images**: the content export references images by URL; download the brand images (white forest, logo,
   threads) at original resolution into `assets/` folders of the backup.
9. Record in `backup-manifest.txt`: date, Ghost version (Settings > About), active theme name, file list.

Restore paths are in `rollback_guide.md`.
