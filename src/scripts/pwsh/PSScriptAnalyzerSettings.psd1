# PSScriptAnalyzer settings for src/scripts/pwsh (used by VS Code and the Validate workflow).
# Write-Host is intentional: these are interactive console tools that print human-readable
# summaries; machine-readable output uses objects / Write-Output.
# Last updated in project version 0.1.0 (2026-12-22)
@{
    Severity     = @('Error', 'Warning')
    ExcludeRules = @('PSAvoidUsingWriteHost')
}
