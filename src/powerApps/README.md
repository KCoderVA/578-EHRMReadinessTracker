# src/powerApps - canvas app "578 EHRM Readiness Tracker"

This folder holds the canvas Power App, the primary user interface for submission, review and oversight. The app lives in the VA GCC Power Platform environment (make.gov.powerapps.us) and is built live through Canvas Authoring MCP **coauthoring**. This folder keeps a reviewable, versioned copy of its source.

## Folder layout

| Path | Tracked | Contents |
|---|---|---|
| `.unpacked/layoutSourceCode/` | **Yes** | `pac canvas unpack --layout SourceCode` output: `Src/App.pa.yaml`, `Src/Screen1.pa.yaml`, `Src/_EditorState.pa.yaml`, plus the `vX.Y.Z_578EHRMReadinessTracker.msapr` companion archive that `pac canvas pack` needs to rebuild the `.msapp`. This is the **primary, human-readable source** (Power Fx YAML, the same format as coauthoring). |
| `.unpacked/layoutDefault/` | **Yes** | `pac canvas unpack` default ("Experimental", source format 0.30) output: `CanvasManifest.json`, `ControlTemplates.json`, `Src/*.fx.yaml`, `Src/EditorState/*.editorstate.json`, `Src/Themes.json`, `Other/Src/*.pa.yaml`, `Connections/`, `Entropy/`, `pkgs/`. It is kept for full-fidelity diffs of metadata the SourceCode layout hides (app settings, control templates, themes). pac marks this layout as deprecated. |
| `.msapp/` | No (local-only) | Exported packages, named `vX.Y.Z_578EHRMReadinessTracker.msapp`. |
| `.zip/` | No (local-only) | Package exports from make.gov.powerapps.us (Export package), named `vX.Y.Z_578EHRMReadinessTracker_<yyyyMMddHHmmss>.zip`. |
| `.unzipped/` | No (local-only) | Extracted export packages, one sub-folder per zip. They contain environment-specific IDs and are never committed. |

Never hand-edit anything under `.unpacked/`. It is generated. Change the live app through coauthoring (or Studio), then export and unpack again.

## What exists now (source export v0.1.0)

The tracked source was unpacked from `v0.1.0_578EHRMReadinessTracker.msapp`, the first export of the newly created **blank** app (2026-12-22):

- **App:** name "578 EHRM Readiness Tracker", `Theme: =PowerAppsTheme`, modern themes enabled, app description set. There is no `OnStart`, and no data sources or connections; the export predates the SharePoint hookup.
- **Screen1:** the default responsive layout. `ScreenContainer1` is a vertical AutoLayout container holding `HeaderContainer1`, `MainContainer1` and `FooterContainer1`, which have no child controls (control package `groupContainer` 1.5.0).
- A privacy check found no author, connection, data-source, tenant ID or URL values in the export.

The **live** app is already ahead of this export. Coauthoring block v0.1.1 connected the 10 `Ehrm*` SharePoint lists and added `App.OnStart` (`varAppVersion`) plus the test labels `lblHomeTitle`, `lblHomeVersion` and `lblHomeDataCheck` on Screen1 (see the [CHANGELOG](../../CHANGELOG.md)). Blocks v0.1.2 to v0.1.7 added the home shell (navigation bar, go-live countdown banner, welcome text, footer) and a static `scrHelp` screen, and renamed `Screen1` to **`scrHome`**. The next export and unpack will bring those changes into this folder. **Pending:** the live app is at **v0.1.7** (`App.OnStart` sets `varAppVersion`, `varNavSection` and `varGoLiveDate`; `App.StartScreen` is `scrHome`). Export a `v0.1.7_578EHRMReadinessTracker.msapp` and re-run the unpack before the next release. The plan for the remaining screens is in the [canvas app design and build plan](../../docs/architecture/v0.1.7_CanvasAppBuildPlan.md).

## Refresh the source after app changes

1. In Studio, save (and publish if releasing). Then export: **File → Save as → This computer**, or `pac canvas download`. Save the file as `src/powerApps/.msapp/vX.Y.Z_578EHRMReadinessTracker.msapp`, using the current `VERSION`.
2. Delete the old unpacked folders. Old screens and the old `.msapr` would otherwise linger:

   ```powershell
   Remove-Item src\powerApps\.unpacked\layoutSourceCode, src\powerApps\.unpacked\layoutDefault -Recurse -Force
   ```

3. Unpack both layouts (VS Code task **Canvas: Unpack .msapp to src/powerApps/.unpacked (both layouts)**):

   ```powershell
   pac canvas unpack --msapp src\powerApps\.msapp\vX.Y.Z_578EHRMReadinessTracker.msapp --sources src\powerApps\.unpacked\layoutSourceCode --layout SourceCode
   pac canvas unpack --msapp src\powerApps\.msapp\vX.Y.Z_578EHRMReadinessTracker.msapp --sources src\powerApps\.unpacked\layoutDefault
   ```

4. Review the diff. Check that no tenant, environment or app IDs, internal SharePoint URLs, staff names or emails appear (`Connections/Connections.json` and data-source files once lists are connected). Then run `pwsh src/scripts/pwsh/Test-RepoHygiene.ps1`.
5. Log the export in `CHANGELOG.md`.

Rebuild a package from source (VS Code task **Canvas: Pack layoutSourceCode to .msapp (dist/release)**):

```powershell
pac canvas pack --msapp dist\release\578EHRMReadinessTracker.msapp --sources src\powerApps\.unpacked\layoutSourceCode
```

Tested with Power Platform CLI 2.12.2.

## Conventions

- camelCase names with type prefixes (`lbl`, `btn`, `gal`, `txt`, `drp`, `con`, `scr`, `var`, `col`). Control names are unique across the app. See [power-fx.instructions.md](../../.github/instructions/power-fx.instructions.md).
- Coauthoring works one screen or one small change at a time, with a user Save before and after each push. Each functional block is one patch version. See [copilot-instructions.md](../../.github/copilot-instructions.md).
