# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Cyberalien
param([Parameter(Mandatory)][string]$LegacyDir,[Parameter(Mandatory)][string]$InstallDir,
      [Parameter(Mandatory)][string]$BackupDir)
$ErrorActionPreference='Stop'
function Full([string]$path){[IO.Path]::GetFullPath($path).TrimEnd([IO.Path]::DirectorySeparatorChar)}
function Within([string]$path,[string]$parent){$path.Equals($parent,[StringComparison]::OrdinalIgnoreCase) -or $path.StartsWith($parent+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)}
$legacy=Full $LegacyDir; $target=Full $InstallDir; $backup=Full $BackupDir
if((Within $legacy $target) -or (Within $target $legacy) -or (Within $backup $legacy) -or (Within $backup $target) -or (Within $legacy $backup) -or (Within $target $backup)){throw 'Legacy, managed and backup folders must be separate, without nesting.'}
$registration=Join-Path $target '_cyinstall/app-install.json'
if(-not(Test-Path -LiteralPath $registration)){throw 'Install the CyInstaller offline setup in an empty destination first.'}
if((Get-Content -LiteralPath $registration -Raw | ConvertFrom-Json).app_id -ne 'mrmybal.cy3dview'){throw 'The target belongs to a different application.'}
if(Test-Path -LiteralPath $backup){throw 'Use a new backup directory; existing backups are never overwritten.'}
foreach($dir in @($legacy,$target)){if((Get-Item -LiteralPath $dir).Attributes -band [IO.FileAttributes]::ReparsePoint){throw 'Linked installation folders are not accepted.'}}
foreach($process in (Get-Process -Name Cy3DView -ErrorAction SilentlyContinue)){
    if(-not $process.Path -or (Within (Full $process.Path) $legacy) -or (Within (Full $process.Path) $target)){throw 'Close Cy3DView before copying preferences and plugins.'}
}
$inputs=@()
$settings=Join-Path $legacy 'Cy3DView.ini'
if(Test-Path -LiteralPath $settings){$inputs+=Get-Item -LiteralPath $settings}
$plugins=Join-Path $legacy 'plugins'
if(Test-Path -LiteralPath $plugins){
    $tree=@(Get-Item -LiteralPath $plugins)+@(Get-ChildItem -LiteralPath $plugins -Recurse -Force)
    if($tree | Where-Object { $_.Attributes -band [IO.FileAttributes]::ReparsePoint }){throw 'Linked plugin files are not accepted.'}
    $inputs+=@($tree | Where-Object {-not $_.PSIsContainer})
}
if($inputs | Where-Object {$_.Attributes -band [IO.FileAttributes]::ReparsePoint}){throw 'Linked settings are not accepted.'}
New-Item -ItemType Directory -Path $backup | Out-Null
$copied=0; $kept=0
foreach($file in $inputs){
    $relative=[IO.Path]::GetRelativePath($legacy,$file.FullName)
    $saved=Join-Path $backup $relative; $destination=Join-Path $target $relative
    if(-not(Within (Full $saved) $backup) -or -not(Within (Full $destination) $target)){throw 'Migration path escaped its root.'}
    New-Item -ItemType Directory -Force (Split-Path $saved -Parent) | Out-Null
    Copy-Item -LiteralPath $file.FullName -Destination $saved
    if(Test-Path -LiteralPath $destination){$kept++;continue}
    $parent=Split-Path $destination -Parent
    while((Within $parent $target) -and $parent -ne $target){
        if((Test-Path -LiteralPath $parent) -and ((Get-Item -LiteralPath $parent).Attributes -band [IO.FileAttributes]::ReparsePoint)){throw 'A destination parent is linked.'}
        $parent=Split-Path $parent -Parent
    }
    New-Item -ItemType Directory -Force (Split-Path $destination -Parent) | Out-Null
    Copy-Item -LiteralPath $file.FullName -Destination $destination
    $copied++
}
[pscustomobject]@{copied=$copied;keptExisting=$kept;backupCreated=$true;legacyLeftIntact=$true}
