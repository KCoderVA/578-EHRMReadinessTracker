# src/powerApps/v0.1.21 - canvas app "578 EHRM Readiness Tracker", export v0.1.21

This folder holds the **v0.1.21 export** of the canvas Power App. The app is the primary user interface for submission, review and oversight. It lives in the VA GCC Power Platform environment (make.gov.powerapps.us) and is built live through Canvas Authoring MCP **coauthoring** plus manual Studio edits (D-014).

- What changed since the v0.1.7 export: [v0.1.21_versionDifferences.md](v0.1.21_versionDifferences.md).
- Plan for the rest of the app: [canvas app design and build plan](../../../docs/architecture/v0.1.23_CanvasAppBuildPlan.md).
- Change history by block: [CHANGELOG](../../../CHANGELOG.md), sections 0.1.9 to 0.1.21.

## Folder layout

| Path | Tracked | Contents |
|---|---|---|
| `.zip/` | No (local-only) | `v0.1.21_578EHRMReadinessTracker_20261231044055.zip` (the package export) and its extracted contents. |
| `.msapp/` | No (local-only) | `v0.1.21_578EHRMReadinessTracker.msapp`, the input to `pac canvas unpack`. |
| `.unpacked/layoutSourceCode/` | **Yes** | `--layout SourceCode`: `Src/*.pa.yaml` and the `.msapr` companion needed to repack. **Primary source to read and diff.** |
| `.unpacked/layoutDefault/` | **Yes** | No `--layout`: app settings, control packages, connections, data sources, table definitions, assets and app checker results. |
| `.unpacked/layoutExperimental/` | **Yes** | `--layout Experimental`; identical to `layoutDefault` with pac 2.12.x. |

Never hand-edit anything under `.unpacked/`.

## What the export contains

| Screen | Contents |
|---|---|
| `scrHome` (start) | Role-filtered navigation, go-live countdown, "my services" gallery. |
| `scrCheckIn` | 19-item checklist read from `EhrmChecklistCatalog`, answer buttons, value, notes, per-item report link. Answers stay in `colResponses`. |
| `scrWorkflowPlan` | Workflow Change Plan form and gallery (`colWorkflowChanges`). |
| `scrAttest` | Progress counts, RAG estimate, attestation and submit. |
| `scrSbar` | SBAR form and list of `EhrmSbarReports`. |
| `scrOversight` | Summary tiles, status filter and services gallery. |
| `scrAdmin` | Role view, service editor, directory sync, erase and seed test data (App Owner / Super User). |
| `scrHelp` | Static help and about. |

- **Connections:** SharePoint Online (10 `Ehrm*` lists) and Office 365 Users. Both are standard connectors.
- **App settings:** logo, navy icon tile, data row limit 2000.

## Known issues in this export

- `btnSbarSubmit`, `drpSbarService` and `chkAttAttest` have formula errors, so SBAR submit does not work yet.
- Check-in, workflow, attest and SBAR saves go to local collections, not SharePoint.
- Some Yes/No, Choice, Date and Person columns are still typed as number or text, or are missing. See [section 4 of the differences document](v0.1.21_versionDifferences.md#4-data-sources-and-column-types).
- A sign-in is hard-coded in `scrHome` and `scrAdmin`. Replace it with an `EhrmUserRoles` role check before go-live.

## Privacy note

The tracked files contain the internal SharePoint site URL and list GUIDs (D-014), and the **owner's own work email** in `scrHome` and `scrAdmin` formulas (owner-approved exception, D-015). The scan found no other people's names or emails and no tenant, environment or app IDs. Repeat the scan for every new export.

## Export and unpack a new version

Use the current `VERSION` for `X.Y.Z`:

1. Save (and publish if releasing) in Studio, then export the package.
2. Put the `.zip` in `src/powerApps/vX.Y.Z/.zip/` and extract it. Copy the inner `N…-document.msapp` to `.msapp/vX.Y.Z_578EHRMReadinessTracker.msapp`.
3. Run the VS Code task **Canvas: Unpack .msapp to src/powerApps/vX.Y.Z/.unpacked (all three layouts)**, or:

   ```powershell
   $v = 'X.Y.Z'; $base = "src\powerApps\v$v"; $msapp = "$base\.msapp\v${v}_578EHRMReadinessTracker.msapp"
   pac canvas unpack --msapp $msapp --sources "$base\.unpacked\layoutSourceCode" --layout SourceCode
   pac canvas unpack --msapp $msapp --sources "$base\.unpacked\layoutDefault"
   pac canvas unpack --msapp $msapp --sources "$base\.unpacked\layoutExperimental" --layout Experimental
   ```

4. Move the previous version folder to `archive/src/powerApps/v0.1.x/` (local-only), then write this README and a differences document for the new version.
5. Scan for IDs, names and emails, run `pwsh src/scripts/pwsh/Test-RepoHygiene.ps1`, log the export in the CHANGELOG and update the [index README](../README.md).
