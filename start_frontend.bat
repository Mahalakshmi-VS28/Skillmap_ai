@echo off
title SkillMap AI - React Frontend Dev Server
echo Starting React Frontend Dev Server on http://localhost:3000 ...
set "PATH=%LOCALAPPDATA%\Programs\node-v20.18.0-win-x64;%PATH%"
cd frontend
npm start
pause
