param(
    [Parameter(Mandatory=$true)]
    [int]$Number
)

$url = "https://adventofcode.com/2026/day/$Number/input"

$sessionId = $env:AOCSESSION

if ([string]::IsNullOrEmpty($sessionId)) {
    Write-Error "AOCSESSION environment variable is not set."
    exit 1
}

$cookie = New-Object System.Net.Cookie("session", $sessionId, "/", "adventofcode.com")

$webSession = New-Object Microsoft.PowerShell.Commands.WebRequestSession
$webSession.Cookies.Add($cookie)

$output = "$Number.in.txt"

Invoke-WebRequest `
    -Uri $url `
    -WebSession $webSession `
    -OutFile $output

Write-Host "Downloaded $url -> $output"