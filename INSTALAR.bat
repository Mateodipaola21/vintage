@echo off
setlocal
chcp 65001 >nul
title Instalar /vintage
set "DESTINO=%USERPROFILE%\.claude\skills\vintage"
set "TRABAJO=%USERPROFILE%\vintage-contenido"

if not exist "%~dp0vintage\SKILL.md" (
  echo.
  echo Primero descomprimi el archivo ZIP: clic derecho, "Extraer todo".
  echo Despues abri INSTALAR.bat desde la carpeta extraida.
  goto :mal
)

echo Copiando la skill...
robocopy "%~dp0vintage" "%DESTINO%" /MIR /XD __pycache__ /NFL /NDL /NJH /NJS /NP >nul
if errorlevel 8 (
  echo No se pudo copiar a %DESTINO%
  goto :mal
)
if not exist "%TRABAJO%" mkdir "%TRABAJO%"
if not exist "%TRABAJO%\aprendido.md" >"%TRABAJO%\aprendido.md" echo # Lo que fuimos aprendiendo

set "PY="
py -3 --version >nul 2>&1 && set "PY=py -3"
if not defined PY python --version >nul 2>&1 && set "PY=python"
if not defined PY goto :sinpython

echo Preparando las herramientas de video...
%PY% -m pip install --user --quiet --disable-pip-version-check -r "%DESTINO%\requirements.txt"
if errorlevel 1 (
  echo La skill quedo instalada, pero fallaron las herramientas de video.
  echo Abri Claude y escribi: /vintage preparar
  goto :mal
)
echo.
echo Listo. Cerra y abri Claude, entra en Code y escribi: /vintage
if /i not "%~1"=="/auto" pause
exit /b 0

:sinpython
echo.
echo La skill quedo instalada. Falta Python, que se usa para armar los videos.
echo Abri Claude, entra en Code y escribi: /vintage preparar
if /i not "%~1"=="/auto" pause
exit /b 0

:mal
echo.
if /i not "%~1"=="/auto" pause
exit /b 1
