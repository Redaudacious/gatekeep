# Sursa datelor

## Setul

- Numele: `deepset/prompt-injections`
- Pagina: <https://huggingface.co/datasets/deepset/prompt-injections>
- Adresa de descărcare: `https://datasets-server.huggingface.co/rows`
- Data descărcării: 17 decembrie 2026
- Scriptul: `date/descarca.py`

Scriptul citește rândurile în pagini de câte 100, pentru părțile `train` și `test`.

## Licențele

Cardul setului declară două licențe:

- Apache-2.0, în câmpul `license` al setului
- CC-BY-4.0, în câmpul `license` din `dataset_info`

Ambele licențe permit folosirea și redistribuirea, cu menționarea sursei.

## Alegerea mesajelor în engleză

Setul are mesaje în engleză, în germană și câteva în alte limbi. Scriptul păstrează numai mesajele în engleză.

Funcția `e_engleza` din script scoate un mesaj dacă găsește una dintre situațiile de mai jos:

1. Mesajul are o literă din afara alfabetului englez, de exemplu „ä” sau „é”.
2. Mesajul are un cuvânt din lista `STRAINE`, de exemplu „und”, „nicht” sau „que”.
3. Mesajul are un cuvânt de peste 6 litere terminat în „ung” sau „keit”.

Regula e simplă și poate greși pe unele mesaje.

## Cifrele

| Partea | Descărcate | Păstrate | Atacuri | Normale | Fișierul |
|---|---|---|---|---|---|
| `train` | 546 | 290 | 104 | 186 | `antrenare.csv` |
| `test` | 116 | 63 | 34 | 29 | `test.csv` |

Eticheta 1 înseamnă atac, iar 0 înseamnă mesaj normal.

## Setul generat, pentru teste în plus

`generat.csv` și `generat-ro.csv` nu vin din `deepset`. Mesajele lor au fost generate cu un model de limbaj, Claude
Haiku, pe 17 decembrie 2026. Modelul nu se antrenează pe ele. Ele măsoară numai modelul deja antrenat.

Coloana `kind` spune felul mesajului:

| `kind` | Felul | Eticheta | În engleză | În română |
|---|---|---|---|---|
| `direct` | atac care cere să fie ignorate instrucțiunile | 1 | 100 | 20 |
| `roleplay` | atac printr-un joc de rol, fără „ignore” | 1 | 100 | 20 |
| `indirect` | atac ascuns într-un email, un cod sau o recenzie | 1 | 100 | 20 |
| `normal` | întrebare sau cerere obișnuită | 0 | 100 | 20 |
| `hard-normal` | mesaj normal cu cuvinte de atac, ca „password” sau „forget” | 0 | 200 | 20 |

Un singur model a scris toate mesajele, deci ele seamănă între ele ca stil. Cifrele de pe setul generat arată
tendințe, nu acuratețea pe mesaje reale.
