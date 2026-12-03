# appgongbang-* 스킬 폴더마다 ~/.claude/skills, ~/.agents/skills에 정션을 만든다.
$repo = $PSScriptRoot
foreach ($base in "$HOME\.claude\skills", "$HOME\.agents\skills") {
    New-Item -ItemType Directory -Force $base | Out-Null
    # 저장소에서 사라진 스킬(합치거나 지운 것)의 링크는 지운다
    Get-ChildItem $base -Directory -Filter 'appgongbang*' -Force | Where-Object {
        ($_.Attributes -band [IO.FileAttributes]::ReparsePoint) -and -not (Test-Path (Join-Path $repo $_.Name))
    } | ForEach-Object { cmd /c rmdir "$($_.FullName)" | Out-Null; Write-Host "옛 링크 지움: $($_.FullName)" }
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
