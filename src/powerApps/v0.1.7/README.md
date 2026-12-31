# src/powerApps/v0.1.7 - canvas app "578 EHRM Readiness Tracker", export v0.1.7

This folder holds the **v0.1.7 export** of the canvas Power App. The app is the primary user interface for submission, review and oversight. It lives in the VA GCC Power Platform environment (make.gov.powerapps.us) and is built live through Canvas Authoring MCP **coauthoring**. Each export is unpacked into its own `vX.Y.Z/` folder, so the folder keeps a reviewable, versioned copy of the app source (D-014).

- What changed since the blank v0.1.0 app: [v0.1.7_versionDifferences.md](v0.1.7_versionDifferences.md).
- Plan for the rest of the app: [canvas app design and build plan](../../../docs/architecture/v0.1.7_CanvasAppBuildPlan.md).
- Change history by coauthoring block: [CHANGELOG](../../../CHANGELOG.md), sections 0.1.1 to 0.1.7.

## Folder layout

| Path | Tracked | Contents |
|---|---|---|
| `.zip/` | No (local-only) | `v0.1.7_578EHRMReadinessTracker_20261230105930.zip`, the package exported from make.gov.powerapps.us, and its extracted contents (`manifest.json`, `Microsoft.PowerApps/apps/<id>/…`). The package holds environment-specific IDs and is never committed. |
| `.msapp/` | No (local-only) | `v0.1.7_578EHRMReadinessTracker.msapp`, the app document taken from the package. It is the input to `pac canvas unpack`. |
| `.unpacked/layoutSourceCode/` | **Yes** | `pac canvas unpack --layout SourceCode` output: `Src/App.pa.yaml`, `Src/scrHome.pa.yaml`, `Src/scrHelp.pa.yaml`, `Src/_EditorState.pa.yaml`, and the `N<documentId>-document.msapr` companion archive that `pac canvas pack` needs. It is the **primary, human-readable source** (Power Fx YAML, the same format as coauthoring). Review and diff this layout. |
| `.unpacked/layoutDefault/` | **Yes** | `pac canvas unpack` with no `--layout`. It holds the metadata the SourceCode layout hides: `CanvasManifest.json` (app settings), `ControlTemplates.json`, `Connections/`, `DataSources/`, `pkgs/` (control packages and `TableDefinitions/`), `Assets/logo.jpg`, `Src/*.fx.yaml`, `Src/Themes.json`, `Src/EditorState/`, `Other/` and `Entropy/`. |
| `.unpacked/layoutExperimental/` | **Yes** | `pac canvas unpack --layout Experimental`. In this export it is byte-for-byte identical to `layoutDefault`, because pac 2.12.x uses the Experimental layout as its default. pac marks it as deprecated. |
| `README.md` | Yes | This file. |
| `v0.1.7_versionDifferences.md` | Yes | Differences from the v0.1.0 export. |

Never hand-edit anything under `.unpacked/`. It is generated. Change the live app through coauthoring (or Studio), then export and unpack a new version folder.

Older version folders move to the local archive (`archive/src/powerApps/v0.1.x/vX.Y.Z/`) when a newer export is unpacked. Git history keeps their tracked source.

## What the v0.1.7 export contains

- **App:**
  - `App.OnStart` sets `varAppVersion` (`"0.1.7"`), `varNavSection` (`"home"`) and `varGoLiveDate` (2027-01-04);
  - `App.StartScreen` is `scrHome`, and the theme is `PowerAppsTheme`;
  - the app icon is `logo.jpg` on a dark navy tile, the data row limit is 2000, and the description reads "v0.1.7 - A facility-level EHRM Readiness Tracking app…".
- **`scrHome`:** this screen is `Screen1`, renamed and built out. It has:
  - a navy header (`lblHomeTitle`, `lblHomeUser`, `lblHomeVersion`);
  - the navigation bar `conHomeNav`. **Home** and **Help** work; **My check-in**, **SBAR escalations**, **Executive oversight** and **Admin** show a "coming in a later version" notification;
  - the go-live countdown banner `lblHomeBanner`;
  - welcome and intro text in `MainContainer1`, and a footer.
- **`scrHelp`:** static help and about content: purpose, the readiness checklist, the Workflow Change Plan, SBAR escalations and support contact. It has a **Back** button and shows the version.
- **Data sources:** the 10 `Ehrm*` SharePoint lists, over one SharePoint Online connection. The screens don't read them yet. The cached schemas show the lists still in their raw Excel-import state: `field_N` internal names, and most columns typed as text or number. Only `ServiceLine_choice`, `SubmissionStatus_choice`, `OverallRag_choice` and `ReviewStatus_choice` read as Choice columns, and no Person columns exist yet. See [section 4 of the differences document](v0.1.7_versionDifferences.md#4-data-sources-and-connections).
- **Controls used:** `GroupContainer` 1.5.0 (AutoLayout), `ModernText` 1.0.2 and `ModernButton` 1.0.0.
- **App checker:** no findings (`Entropy/AppCheckerResult.sarif`).

### Privacy note

`Connections/Connections.json`, `DataSources/*.json` and `pkgs/TableDefinitions/*.json` contain the internal SharePoint site URL and the list GUIDs. The owner approved tracking them (D-014). A scan found no emails, staff names, or tenant, environment or app IDs, and `CanvasManifest.json` has an empty `Author`. Repeat this check for every new export before committing.

## Export and unpack a new version

Use the current `VERSION` for `X.Y.Z`:

1. In Studio, save (and publish if releasing).
2. On make.gov.powerapps.us, export the package (**Export package**). Save it as `src/powerApps/vX.Y.Z/.zip/vX.Y.Z_578EHRMReadinessTracker_<yyyyMMddHHmmss>.zip` and extract it in place.
3. Copy the inner `Microsoft.PowerApps/apps/<id>/N…-document.msapp` to `src/powerApps/vX.Y.Z/.msapp/vX.Y.Z_578EHRMReadinessTracker.msapp`. You can also use **File → Save as → This computer** or `pac canvas download`.
4. Unpack all three layouts. You can use the VS Code task **Canvas: Unpack .msapp to src/powerApps/vX.Y.Z/.unpacked (all three layouts)**, or run:

   ```powershell
   $v = 'X.Y.Z'; $base = "src\powerApps\v$v"; $msapp = "$base\.msapp\v${v}_578EHRMReadinessTracker.msapp"
   pac canvas unpack --msapp $msapp --sources "$base\.unpacked\layoutSourceCode" --layout SourceCode
   pac canvas unpack --msapp $msapp --sources "$base\.unpacked\layoutDefault"
   pac canvas unpack --msapp $msapp --sources "$base\.unpacked\layoutExperimental" --layout Experimental
   ```

5. Move the previous version folder to `archive/src/powerApps/v0.1.x/` (local-only). Copy this README into the new folder and update it, then write a `vX.Y.Z_versionDifferences.md`.
6. Check for tenant, environment or app IDs, staff names and emails, and run `pwsh src/scripts/pwsh/Test-RepoHygiene.ps1`.
7. Log the export in `CHANGELOG.md` and update the links in the [index README](../README.md).

To rebuild a package from source, use the VS Code task **Canvas: Pack vX.Y.Z layoutSourceCode to .msapp (dist/release)**, or run:

```powershell
pac canvas pack --msapp dist\release\v0.1.7_578EHRMReadinessTracker.msapp --sources src\powerApps\v0.1.7\.unpacked\layoutSourceCode
```

Tested with Power Platform CLI 2.12.2.

## Conventions

- Names are camelCase with type prefixes (`lbl`, `btn`, `gal`, `txt`, `drp`, `con`, `scr`, `var`, `col`). Control names are unique across the app. See [power-fx.instructions.md](../../../.github/instructions/power-fx.instructions.md).
- Coauthoring works one screen or one small change at a time, and the user saves before and after each push. Each functional block is one patch version. See [copilot-instructions.md](../../../.github/copilot-instructions.md).
- The default containers `ScreenContainer1`, `HeaderContainer1`, `MainContainer1` and `FooterContainer1` keep their template names on `scrHome`. Rename them to camelCase in a later block.
