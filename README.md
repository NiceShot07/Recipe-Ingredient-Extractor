# Recipe Ingredient Extractor

Proiect pentru materia Natural Language Processing and Text Mining,
realizat în Python și Google Colab.

## Scop

Programul extrage cantitatea, unitatea de măsură și numele ingredientului
din expresii de ingrediente în limba engleză.

Exemplu:

| Text | Cantitate | Unitate | Ingredient |
|---|---:|---|---|
| 2 tablespoons olive oil | 2.0 | tablespoon | olive oil |
| 1/2 cup milk | 0.5 | cup | milk |
| salt to taste | — | — | salt |

Programul lucrează cu linii de ingrediente, nu cu instrucțiunile
unei rețete complete.

## Metodă

Am implementat și comparat două variante:

1. Extragere bazată pe expresii regulate și un dicționar de unități.
2. Un sistem combinat: reguli pentru cantitate și unitate,
   plus un clasificator pentru numele ingredientului.

Clasificatorul folosește regresie logistică. Pentru fiecare token,
prezice dacă face parte din numele ingredientului.

Caracteristicile includ tokenul curent, vecinii săi, poziția relativă
și câteva informații simple despre token.

Etichetele de antrenare sunt generate automat prin căutarea numelui
de referință în text. Pentru antrenare folosim doar exemplele în care
acesta apare exact o singură dată.

## Date

Sursa este datasetul NYT Ingredient Phrase Tagger:
https://github.com/nytimes/ingredient-phrase-tagger

Repository-ul sursă declară licența Apache 2.0.

Datasetul original conține 179.207 expresii de ingrediente.

În pregătirea datelor:
- am eliminat 539 de rânduri fără text sau fără numele ingredientului;
- am pus deoparte textele cu adnotări contradictorii;
- am eliminat repetările textelor rămase.

Am obținut 79.367 de exemple unice:

| Set | Exemple |
|---|---:|
| Antrenare | 63.493 |
| Validare | 7.937 |
| Test | 7.937 |

Seturile nu au texte în comun după uniformizarea literelor și spațiilor.
Datasetul nu conține identificatori de rețetă, deci separarea este
realizată la nivel de expresie.

Pentru clasificator am putut eticheta automat 60.406 dintre exemplele
de antrenare, reprezentând 576.751 de tokenuri.

Evaluarea extragerii folosește toate exemplele din validare și test,
inclusiv cele care nu pot fi aliniate automat.

## Rezultate finale pe test

| Câmp | Reguli | Sistem combinat |
|---|---:|---:|
| Cantitate | 91,87% | 91,87% |
| Unitate | 82,13% | 82,13% |
| Ingredient | 29,32% | 62,72% |
| Toate câmpurile simultan | 26,71% | 48,33% |

Sistemul combinat îmbunătățește potrivirea tuturor câmpurilor
cu 21,62 puncte procentuale.

Procentele reprezintă potrivirea cu adnotările de referință:
- cantitățile sunt comparate cu o toleranță numerică mică;
- cantitatea de referință 0 este considerată nespecificată;
- unitățile cunoscute sunt aduse la o formă comună;
- ingredientele sunt comparate exact după uniformizarea literelor
  și a spațiilor.

Setul de test nu a fost folosit pentru ajustarea soluției.

## Structura proiectului

- `notebooks/01_data_exploration.ipynb` — explorarea, curățarea
  și împărțirea datelor.
- `notebooks/02_rule_based_extraction.ipynb` — normalizarea textului,
  regulile de extracție și evaluarea lor.
- `notebooks/03_classification.ipynb` — clasificatorul, sistemul
  combinat, evaluarea finală și demonstrația.
- `rules.py` — funcțiile comune pentru extragerea cu reguli.
- `data/processed/recipe_ingredient_data/` — seturile CSV.
- `recipe_results.csv` — exemplu de rezultat exportat.

## Rulare în Google Colab

1. Deschide notebookul dorit din folderul `notebooks`.
2. Apasă „Open in Colab”.
3. Selectează „Runtime → Run all”.

Notebookurile încarcă datele necesare din GitHub.
Notebookul 3 antrenează modelul în sesiunea curentă și încarcă
regulile din `rules.py`.

Pentru demonstrație, modifică lista `recipe_ingredients` din
notebookul 3 și rulează celula. Rezultatele pot fi exportate în CSV.

Fișierele create în `/content` sunt temporare și trebuie descărcate
pentru a fi păstrate după închiderea sesiunii.

## Instrumente

- Python
- Google Colab
- pandas
- NumPy
- scikit-learn
- re și fractions din biblioteca standard Python

## Limite

- Dicționarul de unități nu acoperă toate formele posibile.
- Regulile nu gestionează complet intervalele sau expresiile complexe.
- Clasificatorul poate omite cuvinte utile sau păstra cuvinte greșite.
- Reconstruirea ingredientului poate introduce spații lângă punctuație.
- Adnotările sursă pot fi imperfecte.
- Rezultatele se referă la subsetul selectat, din care au fost
  excluse textele cu adnotări contradictorii.

## Verificare

Cele trei notebookuri au fost rulate de la început, după repornirea
sesiunilor Colab, fără erori de execuție.
