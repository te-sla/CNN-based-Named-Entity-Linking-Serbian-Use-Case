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

The `data/` directory includes one prepared notebook dataset:

- `data/sentences_shuffled.pkl`: a single shuffled list of prepared `(text, annotation)` training examples loaded by the notebooks.

The original source-split `.pkl` files were combined into this one shuffled file. The corpus segmentation used during experiment preparation is intentionally not published.

`data/dataset_v4.pkl` is intentionally not included. It contains data derived from Leximirka, which is proprietary and cannot be redistributed in this repository. The file `data/leximirka_examples/sentences-10k-sintetic_shuffled.xml` is included only as a human-readable demonstration sample of synthetic Leximirka-style sentences and entity markup. It is not loaded by the notebooks and is not required to run the code.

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

The notebooks load prepared data with `Path('data').rglob('*.pkl')`, which currently resolves to `data/sentences_shuffled.pkl`. The XML file under `data/leximirka_examples/` is for reading and documentation only.

## Citation

If you use this code, notebooks, data preparation, or model artifacts, please cite the accompanying paper:

```bibtex
@article{IkonicNesic2026CNN,
  author    = {Ikoni{\'c} Ne{\v{s}}i{\'c}, M. and Petalinkar, S. and Kitanovi{\'c}, O. and Stankovi{\'c}, R. and Utvi{\'c}, M.},
  title     = {CNN-based Named Entity Linking: Serbian Use Case},
  journal   = {Poznan Studies in Contemporary Linguistics},
  year      = {2026},
  note      = {In press},
}
```
