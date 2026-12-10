@echo off
rem Orbit: Naver mail (IMAP) connect - DESIGN 64.1. Password goes to Windows Credential Manager only.
rem   --remove  : disconnect
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
"C:\Users\PC1\AppData\Local\Programs\Python\Python38\python.exe" "%~dp0mail_setup.py" %*
