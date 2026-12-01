# Date pregătite

Acest folder conține seturile generate în notebookul
`notebooks/01_data_exploration.ipynb`.

- `train.csv`: 63.493 de exemple pentru antrenare.
- `validation.csv`: 7.937 de exemple pentru validare.
- `test.csv`: 7.937 de exemple pentru evaluarea finală.

Seturile nu au texte normalizate în comun. Textele cu adnotări
contradictorii au fost excluse din această primă versiune.

Coloane: ingredient_text, quantity, unit, ingredient, text_key.

Sursa datelor:
https://github.com/nytimes/ingredient-phrase-tagger

Repository-ul sursă declară licența Apache 2.0.

Cantitățile sunt păstrate ca în sursă. Valoarea 0 poate indica
o cantitate nespecificată și necesită tratare separată.

Setul de test nu trebuie folosit pentru ajustarea regulilor
sau a modelului.
