New-Item -Path "C:\ProgramResources" -ItemType Directory -Force | Out-Null
New-Item -Path "C:\ProgramResources\AsteroidDefender" -ItemType Directory -Force | Out-Null
Copy-Item -Path "audio" -Destination "C:\ProgramResources\AsteroidDefender\" -Force -Recurse
Copy-Item -Path "images" -Destination "C:\ProgramResources\AsteroidDefender\" -Force -Recurse
Copy-Item -Path "high_scores" -Destination "C:\ProgramResources\AsteroidDefender\" -Force -Recurse

$TargetFile = "dist\main\main.exe"
$ShortcutFile = "$env:USERPROFILE\Desktop\AsteroidDefender.lnk"

$WScriptShell = New-Object -ComObject WScript.Shell
$Shortcut = $WScriptShell.CreateShortcut($ShortcutFile)
$Shortcut.TargetPath = $TargetFile
$Shortcut.WorkingDirectory = Split-Path -Path $TargetFile
$Shortcut.Save()
