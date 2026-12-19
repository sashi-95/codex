# Rollback guide

| What went wrong | Rollback | Time |
|---|---|---|
| Theme looks broken | Settings > Design > Change theme > activate the previous theme (it stays installed; versioned names never overwrite it) | 1 min |
| A theme version has a bug | Activate the previous `thirtythird-<version>` | 1 min |
| URLs changed unexpectedly | Settings > Labs > Routes > upload the backed-up routes.yaml | 2 min |
| Redirects wrong | Labs > Redirects > upload backed-up redirects file | 2 min |
| Navigation or settings wrong | Re-enter from the screenshots taken during backup | 5 min |
| Code injection removed something needed | Paste back from `code-injection.txt` | 2 min |
| Content damaged | Settings > Advanced > Import content from the JSON export (imports add posts; delete the damaged versions manually first) | 15–30 min |
| Membership / Stripe misconfigured | Turn "Show Society" off in theme settings; in Settings > Membership set sign-up access to "Nobody" or "Free only"; Stripe can be disconnected without deleting subscriptions only with care — contact Ghost support before disconnecting a live Stripe account | 5 min |

Never delete the previous theme until the new one has run without problems for at least two weeks.
Never import members as a rollback without founder approval (it can trigger emails).
