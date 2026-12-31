# src/powerApps - canvas app "578 EHRM Readiness Tracker"

The canvas Power App is the primary user interface for submission, review and oversight. It lives in the VA GCC Power Platform environment (make.gov.powerapps.us) and is built live through Canvas Authoring MCP coauthoring.

Each export of the app is unpacked into its own version folder (D-014):

| Version folder | Exported | Contents |
|---|---|---|
| [v0.1.7/](v0.1.7/README.md) (**current**) | 2026-12-30 | `scrHome` shell, `scrHelp`, 10 SharePoint data sources. [Differences from v0.1.0](v0.1.7/v0.1.7_versionDifferences.md) |

The live app is now at **0.1.21** (six more screens, admin tools and the service editor; see the [CHANGELOG](../../CHANGELOG.md), sections 0.1.9–0.1.21). It has not been exported since v0.1.7. The next export should go in a new `v0.1.21/` folder (`.zip/`, `.msapp/`, then `pac canvas unpack` into `.unpacked/`). Before committing it, remove the hard-coded owner sign-in from the scrHome formulas.

Earlier exports (v0.1.0, the blank app) are in git history and in the local archive (`archive/src/powerApps/v0.1.x/`).

In every version folder, only `.unpacked/` (the `pac canvas unpack` output) and the markdown files are tracked. `.msapp/` and `.zip/` stay local-only. The current version's README explains the export and unpack steps, and the [build plan](../../docs/architecture/v0.1.7_CanvasAppBuildPlan.md) describes the finished app.
