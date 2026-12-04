"""Write colab_run_all.ipynb (plain JSON, no extra dependency)."""
import json


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.strip().splitlines(keepends=True)}


def code(text):
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
            "source": text.strip().splitlines(keepends=True)}


cells = [
    md("""
# Beyond Generic Controls — run all experiments

This notebook runs every experiment for the paper and saves the results to your Google Drive.

**Before you start:** *Runtime → Change runtime type → T4 GPU*.

**Time:** classical systems ~1 minute; neural systems roughly 1–2 hours on a T4 (most of it is
fine-tuning 10 cross-encoders). If Colab disconnects, just run all cells again: finished systems
are saved in Drive and skipped.
"""),
    md("## 1. Connect Google Drive and unpack the code\nUpload `ctrlmap_code.zip` to **My Drive** first."),
    code("""
from google.colab import drive
drive.mount('/content/drive')
import os
WORK = '/content/drive/MyDrive/ctrlmap'
if not os.path.exists(WORK):
    !unzip -q /content/drive/MyDrive/ctrlmap_code.zip -d /content/drive/MyDrive/
%cd $WORK
!ls
"""),
    md("## 2. Install libraries and download the data\nIf Colab shows *Restart session* after installing, click it, then run cell 1 again and continue from here."),
    code("""
!pip install -q -r requirements.txt
!bash download_data.sh
import torch; print('GPU:', torch.cuda.is_available(), torch.cuda.get_device_name(0) if torch.cuda.is_available() else '')
"""),
    md("## 3. Classical systems (popularity, TF-IDF, BM25, learned ranker)"),
    code("!python run_classical.py"),
    md("## 4. Neural systems (dense, cross-encoders, fine-tuning, Lee et al. reproduction)\n"
       "Takes the longest. Safe to re-run after a disconnect."),
    code("!python -W ignore run_neural.py 2>&1 | grep -vE 'it/s\\]|s/it\\]'"),
    md("## 4b. Stacked rankers (combine all systems with the prior)"),
    code("!python run_stacking.py"),
    md("## 5. Main results table, four thresholds"),
    code("""
for tau in ['0.05', '0.10', '0.15', '0.20']:
    !python evaluate_all.py --tau $tau > /dev/null
!cat results/main_table_tau0.10.md
"""),
    md("## 6. Analyses: classical and neural"),
    code("""
!python run_analyses.py --tag _classical
!python run_analyses.py --tag _neural --text "Cross-encoder BGE-reranker-base zero-shot (Q-bridge)" --ranker "Learned ranker (Cross-encoder zero-shot + prior) (Q-bridge)"
!python run_analyses.py --tag _stack --text "TF-IDF (Q-bridge)" --ranker "Stacked ranker (all text signals + prior)"
!python compare_pairs.py --tag _stack
"""),
    md("## 7. Download the results\nAlso saved in Drive under `ctrlmap/results/`."),
    code("""
!zip -qr results.zip results
from google.colab import files
files.download('results.zip')
"""),
]

nb = {"cells": cells, "metadata": {"accelerator": "GPU", "colab": {"provenance": []},
                                   "kernelspec": {"display_name": "Python 3", "name": "python3"},
                                   "language_info": {"name": "python"}},
      "nbformat": 4, "nbformat_minor": 0}
json.dump(nb, open("colab_run_all.ipynb", "w"), indent=1)
print("written")
