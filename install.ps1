# appgongbang-* 스킬 폴더마다 ~/.claude/skills, ~/.agents/skills에 정션을 만든다.
$repo = $PSScriptRoot
foreach ($base in "$HOME\.claude\skills", "$HOME\.agents\skills") {
    New-Item -ItemType Directory -Force $base | Out-Null
    Get-ChildItem $repo -Directory -Filter 'appgongbang*' | ForEach-Object {
        $link = Join-Path $base $_.Name
        $item = Get-Item $link -Force -ErrorAction SilentlyContinue
        if ($item -and -not ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
            Write-Warning "실제 폴더가 있어 건너뜀: $link"; return
        }
        if ($item) { cmd /c rmdir "$link" | Out-Null }
        cmd /c mklink /J "$link" "$($_.FullName)" | Out-Null
        Write-Host "정션: $link"
    }
}
