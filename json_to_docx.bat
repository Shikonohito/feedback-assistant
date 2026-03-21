@echo off
set PYTHON_PATH=.venv\Scripts\python.exe
set SCRIPT_PATH=.\scripts\json_to_docx.py

if "%~2"=="" (
    %PYTHON_PATH% %SCRIPT_PATH% "%~1"
) else (
    %PYTHON_PATH% %SCRIPT_PATH% "%~1" "%~2"
)
