# Regulile echipei, pentru orice agent

Proiectul „Paznicul” e un detector de prompt injection. Un SVM liniar învață din mesaje, iar multiplicatorii lui îi caută
un algoritm evolutiv. Proiectul e pentru materia Inteligența artificială și îl prezintă trei studenți: David, Cosmin și
Mihai.

## Înainte de lucru

1. Citește issue-ul pe care ți-l dă omul. Lucrează numai la el.
2. Citește fișierul din `gatekeep/` și testele lui din `teste/`.
3. Verifică ramura cu `git status`. Nu lucra pe `main`.

## Codul

- Scrie Python simplu, pe care un student îl poate explica la prezentare.
- Folosește numai biblioteca standard, numpy și matplotlib. scikit-learn apare numai în `gatekeep/evaluare.py`.
- Nu schimba numele, parametrii și rezultatul unei funcții din contract. Dacă pare greșită, spune-i omului.
- Atinge numai fișierele scrise în issue. Nu repara fișierele altui coleg. Propune un issue de defect.
- Nu slăbi și nu șterge un test ca să treacă.
- Scrie un comentariu numai când codul nu spune de ce.
- Nu copia cod din alte proiecte sau de pe internet. Facultatea verifică plagiatul.
- Nu scrie în cod chei, parole, adrese de email, nume de familie sau grupe.

## Algoritmul

- Algoritmul evolutiv e varianta standard din cursul 4, cu codare reală.
- Ajustarea constrângerilor e făcută de echipă. Nu scrie că e cea din secțiunea V.C a articolului cerut, fiindcă textul
  articolului n-a fost citit.
- Rezultatele principale sunt pe mesajele de antrenare. Cele de test sunt în plus.
- Scrie numai cifre tipărite de program. Nu rotunji în favoarea proiectului.

## Când ai terminat

1. Rulează testele issue-ului, apoi toate testele:

   ```bash
   python -m unittest discover -s teste
   ```

2. Spune omului ce trece, ce pică și ce e sărit.
3. Explică pe scurt fiecare funcție scrisă și pune-i cele două întrebări din issue.
4. Lasă omul să citească schimbarea. Omul face commitul, din contul lui.

Commitul e o propoziție în română, care spune de ce. Nu face un commit în numele altui coleg.

## Cum scrii documentele

Documentele sunt în română, cu diacritice. Regulile vin din ASD-STE100, standardul pentru texte tehnice fără ambiguitate.

1. Scrie o singură idee într-o propoziție.
2. Scrie cel mult 20 de cuvinte într-o instrucțiune și cel mult 25 într-o descriere.
3. Nu folosi punct și virgulă.
4. Scrie instrucțiunea la imperativ, iar descrierea la persoana a treia.
5. Spune cine face acțiunea.
6. Folosește un singur cuvânt pentru un lucru.
7. Explică un termen la prima folosire.
8. Scrie trei pași sau mai mulți ca listă numerotată.
9. Nu scrie adjective de reclamă. Scrie cifra.
10. Păstrează nesiguranța: „poate” nu devine „sigur”.

La un capitol din `documentatie/`, pune-i întâi omului întrebări. Scrie din răspunsurile lui, ca textul să fie al lui.
