@echo off
cd "C:\Users\Brayden Donovan\Desktop\addMusic"
call conda activate musicenv

:loop
set /p userInput=Enter YouTube URL: 
if "%userInput%"=="" goto end
python addMusic.py %userInput%
echo.
set userInput=
goto loop

:end