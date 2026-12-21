# Recipe Ingredient Extractor

A Natural Language Processing and Text Mining university project in Python.
The complete project runs in one Google Colab notebook.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NiceShot07/Recipe-Ingredient-Extractor/blob/main/notebooks/recipe_ingredient_extractor.ipynb)

## Goal

Extract the quantity, unit and ingredient name from English ingredient lines.

| Input | Quantity | Unit | Ingredient |
|---|---:|---|---|
| 2 tablespoons olive oil | 2 | tablespoon | olive oil |
| 1/2 cup milk | 0.5 | cup | milk |
| salt to taste | — | — | salt |

The input is one ingredient line at a time, rather than a complete recipe with instructions.

## Approach

We compare two methods:

- **Rules:** regular expressions identify quantities, a dictionary standardizes units, and simple text rules estimate the ingredient name.
- **Hybrid:** the same rules extract quantity and unit, while a logistic regression classifier selects ingredient-name tokens.

The classifier uses the current token, neighbouring tokens, relative position and simple token properties. Training labels are generated automatically by matching the reference ingredient to a single occurrence in the input text. Reference names are not supplied during prediction.

## Dataset

Source: [NYT Ingredient Phrase Tagger](https://github.com/nytimes/ingredient-phrase-tagger).
The source repository declares the Apache 2.0 license.

The notebook downloads the original **179,207 rows** automatically. It removes incomplete examples, repeated texts and texts with conflicting reference answers, leaving **79,367 unique examples**.

| Split | Examples |
|---|---:|
| Training | 63,493 |
| Validation | 7,937 |
| Test | 7,937 |

Normalized texts do not overlap between splits. Recipe identifiers are unavailable, so separation is at ingredient-line level. The classifier is trained on 60,406 automatically aligned training lines, containing 576,751 tokens. Extraction evaluation includes every line in each evaluation split.

## Final test results

Agreement with the reference answers on **7,937 test examples**:

| Field | Rules | Hybrid |
|---|---:|---:|
| Quantity | 91.87% | 91.87% |
| Unit | 82.13% | 82.13% |
| Ingredient | 29.32% | 62.72% |
| All three fields | 26.71% | 48.33% |

The hybrid method improves agreement for all three fields by **21.62 percentage points**.

Quantities use a small numerical tolerance; reference quantity 0 is treated as unspecified. Known unit spellings are standardized. Ingredient names require exact agreement after normalizing case and whitespace. The test set is reserved for final reporting, not tuning.

## Run in Google Colab

1. Click **Open in Colab** above.
2. Select **Runtime → Run all** and wait for training and evaluation to finish.
3. In **Interactive demonstration**, enter one English ingredient line per row and click **Extract**.
4. Run **Export results** to download the latest predictions and test scores as CSV files.

The notebook includes a dataset summary, result tables and a comparison chart. The interactive controls need an active Colab runtime; GitHub only previews the notebook. Files created in the Colab runtime are temporary, so download exports you want to keep.

## Main file

[`notebooks/recipe_ingredient_extractor.ipynb`](notebooks/recipe_ingredient_extractor.ipynb) contains data preparation, rules, classification, evaluation and the interactive demonstration. It loads the source dataset directly and does not depend on the earlier notebooks or `rules.py`.

Earlier development versions remain available in the Git history.

## Libraries

Python, pandas, NumPy, scikit-learn, Matplotlib and ipywidgets, plus the standard-library modules re and fractions.

## Limitations

- Rules do not fully handle quantity ranges, packaging details or unknown units.
- The classifier can select incorrect tokens, omit useful words or select non-adjacent words.
- Joining selected tokens may introduce spaces around punctuation.
- Automatically generated labels and source annotations can be imperfect.
- Results describe the selected subset, excluding texts with conflicting reference answers.
