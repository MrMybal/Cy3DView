# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Cyberalien
param([string]$EngineDir=$env:CYINSTALLER_ENGINE_DIR,[string]$PackageDir='',
      [string]$OutputDir='',[string]$Previous='',[string]$Manifest='',
      [string]$Changelog='',[string]$Version='',[switch]$NoWebSetup)
$ErrorActionPreference='Stop'
$arguments=@((Join-Path $PSScriptRoot 'build_installer.py'))
foreach($entry in @(@('--engine-dir',$EngineDir),@('--package-dir',$PackageDir),
    @('--output-dir',$OutputDir),@('--previous',$Previous),@('--manifest',$Manifest),
    @('--changelog',$Changelog),@('--version',$Version))){
    if($entry[1]){$arguments+=$entry}
}
if($NoWebSetup){$arguments+='--no-websetup'}
& python @arguments
if($LASTEXITCODE -ne 0){throw 'CyInstaller GitHub-mode release generation failed.'}
