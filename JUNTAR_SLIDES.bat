@echo off
cd /d "%~dp0SLIDES"
for %%n in (CANTATA_2026_1_NORMAL_16x9 CANTATA_2026_2_4x3_QUALIDADE_NORMAL CANTATA_2026_3_4x3_LEVE_720p) do copy /b "%%n.pptx.part*" "..\%%n.pptx"
pause
