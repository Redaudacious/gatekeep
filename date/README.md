# Setul de date

Folosim setul public [deepset/prompt-injections](https://huggingface.co/datasets/deepset/prompt-injections). Eticheta 1
înseamnă atac, iar 0 înseamnă mesaj normal.

Setul are 546 de mesaje de antrenare și 116 de test. Cam o treime sunt în germană, iar câteva în alte limbi. Păstrăm
numai mesajele în engleză: 290 de antrenare, cu 104 atacuri, și 63 de test, cu 34 de atacuri. Un vocabular de 500 de
cuvinte, împărțit între două limbi, ar avea mai puține exemple pentru fiecare cuvânt.

Fișierele `antrenare.csv` și `test.csv` nu sunt încă adăugate.
