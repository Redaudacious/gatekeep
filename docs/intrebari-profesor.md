# Întrebările profesorului

Fiecare răspunde la partea lui, dar toți trei citesc tot. Cifrele rezultatelor stau în `documentatie/`, după
experimente.

## Despre problemă și date (David)

**Ce e un prompt injection?**
Un mesaj care încearcă să schimbe instrucțiunile unui model de limbaj. Modelul citește regulile și conținutul ca pe același
text, deci le poate încurca.

**De unde sunt datele?**
Din setul public deepset/prompt-injections, de pe Hugging Face. Antrenarea are 546 de mesaje, din care 203 sunt atacuri.
Testul are 116 mesaje.

**De ce TF-IDF?**
Dă o listă de numere pe care o putem explica: fiecare coloană e un cuvânt. Un cuvânt rar în set primește o pondere mai
mare.

**De ce logaritm în idf?**
Fără logaritm, un cuvânt foarte rar ar domina tot vectorul. Logaritmul păstrează ordinea, dar micșorează diferențele.

**De ce împărțiți vectorul la lungimea lui?**
Ca un mesaj lung să nu aibă scor mare numai fiindcă are mai multe cuvinte.

**Ce e nucleul?**
O funcție care măsoară asemănarea a două mesaje. Folosim nucleul liniar, adică produsul scalar.

## Despre SVM și algoritmul evolutiv (Cosmin)

**Ce maximizați?**
Funcția duală W(α) din cursul 12. Primul termen adună multiplicatorii. Al doilea scade câte puțin pentru fiecare pereche de
mesaje asemănătoare din aceeași clasă.

**De ce problema duală, nu cea primală?**
Cerința proiectului cere problema duală. Ea folosește numai matricea K, deci ar merge și cu alt nucleu.

**Ce e un cromozom?**
Un vector cu 546 de numere reale, câte un multiplicator pentru fiecare mesaj de antrenare.

**Cum respectați constrângerile?**
Aducem fiecare valoare între 0 și C. Apoi înmulțim clasa cu suma mai mare cu raportul dintre suma mică și suma mare. Raportul
e cel mult 1, deci valorile rămân între 0 și C.

**E procedura din secțiunea V.C a articolului?**
Nu. Ajustarea e făcută de noi. Cerința spune că procedura din articol „se poate” folosi, iar noi n-am avut textul
articolului.

**Ce selecție, încrucișare și mutație folosiți?**
Competiție cu 2 indivizi, încrucișare aritmetică și mutație prin resetare. Avem elitism cu un individ. Parametrii de pornire
sunt recomandările din cursul 4.

**De ce nu scade fitness-ul?**
Cel mai bun individ trece neschimbat în generația următoare.

**Găsiți soluția exactă?**
Nu neapărat. Comparăm fitness-ul nostru cu cel al soluției din scikit-learn și scriem diferența în documentație.

**De ce un algoritm evolutiv, dacă există metode exacte?**
Cerința proiectului îl cere. Pentru problema asta, metodele exacte sunt mai rapide. Algoritmul evolutiv e util când funcția
nu are o formă convenabilă.

## Despre model și rezultate (Mihai)

**Cum ajungeți de la α la verdict?**
Calculăm w, suma mesajelor înmulțite cu α și cu eticheta lor. Pragul b e o medie peste vectorii suport. Un mesaj e atac când
w · x + b e cel puțin 0.

**De ce acuratețea singură nu ajunge?**
62,8% din mesajele de antrenare sunt normale. Un program care răspunde mereu „normal” are deja 62,8%. De aceea arătăm și
matricea de confuzie, precizia și recall-ul.

**Ce e recall-ul aici?**
Partea de atacuri pe care programul le recunoaște. Precizia e partea de alarme care sunt atacuri adevărate.

**La ce folosiți scikit-learn?**
Numai la comparație. Antrenarea, TF-IDF-ul și verdictul sunt scrise de noi.

**Cum poate fi păcălit programul?**
Cu sinonime, cu altă limbă sau cu greșeli de scriere. Programul vede cuvinte, nu înțelesuri.

**Ce ați adăuga?**
Grupuri de 3–4 litere, pentru cuvintele scrise strâmb, și un set de mesaje în română.

## Despre lucru

**Cum ați împărțit munca?**
David a făcut datele și TF-IDF-ul, Cosmin algoritmul evolutiv, iar Mihai modelul și fereastra. Commiturile arată asta.

**Ați folosit unelte AI?**
Răspunde cinstit. Spune la ce ai folosit agentul și explică orice funcție pe care o arată profesorul.
