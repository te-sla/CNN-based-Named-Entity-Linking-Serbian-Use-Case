# CNN-based Named Entity Linking: Serbian Use Case

This repository contains the training notebooks and required static artifacts for CNN-based Named Entity Linking (NEL) experiments for Serbian text linked to Wikidata.

The code accompanies the paper "CNN-based Named Entity Linking: Serbian Use Case". The experiments build entity-linking pipelines on top of CNN-based Serbian NER models and compare four training configurations:

| Paper configuration | Training notebook | Base NER model | Linker training setup | Final output model |
| --- | --- | --- | --- | --- |
| `srNEL-all` | [`NEL_SerbNEL - CNN.ipynb`](NEL_SerbNEL%20-%20CNN.ipynb) | `SrpCNNER/` | All seven entity types | `my_output/my_nlp_el_cnn/` |
| `srNEL-top3` | [`NEL_SerbNEL - CNN_1 .ipynb`](NEL_SerbNEL%20-%20CNN_1%20.ipynb) | `SrpCNNER/` | PERS, LOC, and ORG; the notebook discards ROLE, DEMO, EVENT, and WORK | `my_output/my_nlp_el_cnn1/` |
| `srNEL-loc` | [`NEL_SerbNEL - CNN_2 .ipynb`](NEL_SerbNEL%20-%20CNN_2%20.ipynb) | `SrpCNNER/` | LOC only; the notebook discards PERS, ORG, ROLE, DEMO, EVENT, and WORK | `my_output/my_nlp_el_cnn2/` |
| `srNEL-LOCfull` | [`NEL_SerbNEL - CNN LOC.ipynb`](NEL_SerbNEL%20-%20CNN%20LOC.ipynb) | `SRPCNNERLOC/model-best/` | LOC-only training with the specialized location NER model | `my_output/my_nlp_el_cnn_loc/` |

## Contents

Main training notebooks and final output models are listed in the table above.

Local helper code:

- `knowledge_base.py`

Required static NER model inputs:

- `SrpCNNER/`
- `SRPCNNERLOC/model-best/`

Selected training outputs and knowledge-base artifacts:

- `my_output/kb.tsv`
- `my_output/kb_loc.tsv`
- `my_output/my_kb_cnn/`
- `my_output/my_kb_cnn_loc/`
- `my_output/my_nlp_cnn/`
- `my_output/my_nlp_cnn_loc/`
- `my_output/my_nlp_el_cnn/`
- `my_output/my_nlp_el_cnn1/`
- `my_output/my_nlp_el_cnn2/`
- `my_output/my_nlp_el_cnn_loc/`

## Data

The `data/` directory includes prepared `.pkl` files used by the notebooks. Non-pickle intermediate files are intentionally excluded.

`data/dataset_v4.pkl` is intentionally not included. It contains data derived from Leximirka, which is proprietary and cannot be redistributed in this repository. A placeholder directory is provided at `data/leximirka_examples/` for a later selected example file that can be added separately.

Evaluation corpora are not included. In particular, the sr-geography evaluation corpus and other evaluation artifacts from the original working directory were excluded because this repository is a training-notebook copy, not a full evaluation corpus release.

## Environment

Install the Python dependencies from:

```powershell
pip install -r requirements-spacy-hf.txt
```

The notebooks were prepared for spaCy 3.5.4 and related package versions pinned in `requirements-spacy-hf.txt`.

## Notebook Order

Use the notebooks according to the model configuration you want to inspect or retrain:

1. `NEL_SerbNEL - CNN.ipynb` builds the full CNN NEL setup and writes `my_output/my_kb_cnn`, `my_output/my_nlp_cnn`, and `my_output/my_nlp_el_cnn`.
2. `NEL_SerbNEL - CNN_1 .ipynb` uses the shared CNN knowledge base and writes `my_output/my_nlp_el_cnn1`.
3. `NEL_SerbNEL - CNN_2 .ipynb` uses the shared CNN knowledge base and writes `my_output/my_nlp_el_cnn2`.
4. `NEL_SerbNEL - CNN LOC.ipynb` builds the location-only setup and writes `my_output/my_kb_cnn_loc`, `my_output/my_nlp_cnn_loc`, and `my_output/my_nlp_el_cnn_loc`.

The notebooks load prepared data with `Path('data').rglob('*.pkl')`. If you add a selected Leximirka example later, place it deliberately and document its redistribution status before sharing.
