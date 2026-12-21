@echo off
setlocal
cd /d "%~dp0"
set "BASE=%LocalAppData%\Programs\Python\Python312\python.exe"
if exist "env\Scripts\python.exe" goto packages
if exist "%BASE%" goto create
set "BASE=%ProgramFiles%\Python312\python.exe"
if exist "%BASE%" goto create
py -3.12 -c "import tkinter,venv" >nul 2>&1
if errorlevel 1 goto install
py -3.12 -m venv env || goto error
goto packages
:install
echo Python 3.12 x64 is required. Download from python.org and install for this user?
choice /c YN /m "Install Python"
if errorlevel 2 exit /b
echo Downloading and checking Python installer...
powershell.exe -NoProfile -Command "$ErrorActionPreference='Stop'; $ProgressPreference='SilentlyContinue'; [Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; $p=Join-Path $env:TEMP ('python-'+[guid]::NewGuid()+'.exe'); Invoke-WebRequest -UseBasicParsing 'https://www.python.org/ftp/python/3.12.10/python-3.12.10-amd64.exe' -OutFile $p; if((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash -ne '67b5635e80ea51072b87941312d00ec8927c4db9ba18938f7ad2d27b328b95fb'){throw 'Invalid installer hash'}; $proc=Start-Process -FilePath $p -ArgumentList '/passive InstallAllUsers=0 Include_launcher=0 Include_test=0 Include_tcltk=1 Include_pip=1 PrependPath=0 AssociateFiles=0' -Wait -PassThru; if($proc.ExitCode -ne 0){throw $proc.ExitCode}" || goto error
set "BASE=%LocalAppData%\Programs\Python\Python312\python.exe"
:create
"%BASE%" -m venv env || goto error
:packages
env\Scripts\python.exe -c "import customtkinter" >nul 2>&1 || env\Scripts\python.exe -m pip install -q --disable-pip-version-check customtkinter
env\Scripts\python.exe gifts.py
if not errorlevel 1 exit /b
:error
pause
