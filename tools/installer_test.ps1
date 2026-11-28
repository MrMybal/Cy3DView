# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Cyberalien
param([string]$EngineDir=$env:CYINSTALLER_ENGINE_DIR,[string]$BuildDir='',
      [string]$ReleaseDir='',[string]$FixtureExecutable='')
$ErrorActionPreference='Stop'
$projectRoot=Split-Path $PSScriptRoot -Parent
if(-not $BuildDir){$BuildDir=Join-Path $projectRoot 'build/Release'}
$version=[regex]::Match((Get-Content (Join-Path $projectRoot 'CMakeLists.txt') -Raw),'project\(Cy3DView VERSION ([0-9.]+)').Groups[1].Value
if(-not $ReleaseDir){$ReleaseDir=Join-Path $projectRoot "dist/CyInstaller/v$version-win-x64"}
if(-not $FixtureExecutable){$FixtureExecutable=Join-Path $BuildDir 'fixture-0.8.1/Cy3DView.exe'}
& python (Join-Path $PSScriptRoot 'installer_test.py') --engine-dir $EngineDir --build-dir $BuildDir --release-dir $ReleaseDir --fixture-executable $FixtureExecutable
if($LASTEXITCODE -ne 0){throw 'Installer/portable integration tests failed.'}
