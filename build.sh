#!/bin/bash
# Fabrique le mod : work/game/mods/dernier_boulon (les sources .ssl des scripts sont dans work/game/scripts_src).
set -e; cd "$(dirname "$0")"; mkdir -p work/shots work/tmp work/persist; ln -sfn work/shots shots
dotnet build -v q -nologo dernier-boulon.csproj
./bin/Debug/net8.0/town "${@:-make}"
