# Reguli de lucru

## Pașii pentru o sarcină

1. Luăm primul issue neterminat din partea noastră și facem ramura scrisă în el, de exemplu `david/2-tfidf`.
2. Scriem codul și rulăm testele din issue, apoi toate testele.
3. Facem commitul, urcăm ramura și deschidem un pull request.
4. Un coleg citește codul și îl aprobă. Abia apoi ramura intră în `main`.

Fiecare face commituri din contul lui. Mesajul e o propoziție care spune motivul schimbării. La unire păstrăm toate
commiturile.

| Autorul | Verifică | Dacă nu poate |
|---|---|---|
| David | Mihai | Cosmin |
| Cosmin | David | Mihai |
| Mihai | Cosmin | David |

## Codul

- Semnăturile din [proiectare](docs/proiectare.md) se schimbă numai de comun acord.
- Fiecare modifică fișierele lui. Pentru o greșeală în alt fișier deschidem un issue de defect.
- Folosim biblioteca standard, numpy și matplotlib. scikit-learn apare numai în `gatekeep/evaluare.py`, la comparație.
- Algoritmul evolutiv rămâne varianta standard din curs, cu codare reală.
- Un test nu se slăbește și nu se șterge ca să treacă.
- Nu preluăm cod din alte proiecte.
- Testele pentru funcțiile nescrise încă apar ca „skipped”.

## Documentele

Cifrele se iau din ieșirea programului, fără rotunjiri în favoarea noastră. Numele complete, grupele și adresele de email nu
se scriu în depozit.
