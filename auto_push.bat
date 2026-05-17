@echo off

set /p repoName=Nhap ten repository: 
set /p commitMsg=Nhap commit message: 

python create_repo.py %repoName% -m "%commitMsg%"

pause