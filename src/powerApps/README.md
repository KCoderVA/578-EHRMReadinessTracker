# src/powerApps - canvas app "578 EHRM Readiness Tracker"

The canvas Power App is the primary user interface for submission, review and oversight. It lives in the VA GCC Power Platform environment (make.gov.powerapps.us) and is built live through Canvas Authoring MCP coauthoring.

Each export of the app is unpacked into its own version folder (D-014):

| Version folder | Exported | Contents |
|---|---|---|
| [v0.1.21/](v0.1.21/README.md) (**current**) | 2026-12-30 | 8 screens, admin tools and service editor, SharePoint and Office 365 Users. [Differences from v0.1.7](v0.1.21/v0.1.21_versionDifferences.md) |

Earlier exports (v0.1.0 and v0.1.7) are in git history and in the local archive (`archive/src/powerApps/v0.1.x/`).

In every version folder, only `.unpacked/` (the `pac canvas unpack` output) and the markdown files are tracked. `.msapp/` and `.zip/` stay local-only. The current version's README explains the export and unpack steps, and the [build plan](../../docs/architecture/v0.1.23_CanvasAppBuildPlan.md) describes the finished app.
