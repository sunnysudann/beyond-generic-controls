"""Build tiny random BERT models locally, only to test that the neural code runs.
Their scores are meaningless. Output: tiny_models/bi (bi-encoder), tiny_models/ce (cross-encoder).
"""
import os

from tokenizers import Tokenizer, models, normalizers, pre_tokenizers, trainers
from transformers import BertConfig, BertForSequenceClassification, BertModel, BertTokenizerFast

from ctrlmap.data import load_dataset

ds = load_dataset("data/enterprise-attack-16.1.json", "data/NIST_SP-800-53_rev5_catalog.json",
                  "data/nist_800_53-rev5_attack-16.1-enterprise.json")
corpus = [ds.control_text(c) for c in ds.cids] + [ds.query_text(t, True) for t in ds.tids]

tok = Tokenizer(models.WordPiece(unk_token="[UNK]"))
tok.normalizer = normalizers.BertNormalizer(lowercase=True)
tok.pre_tokenizer = pre_tokenizers.BertPreTokenizer()
tok.train_from_iterator(corpus, trainers.WordPieceTrainer(
    vocab_size=3000, special_tokens=["[PAD]", "[UNK]", "[CLS]", "[SEP]", "[MASK]"]))
fast = BertTokenizerFast(tokenizer_object=tok, unk_token="[UNK]", pad_token="[PAD]",
                         cls_token="[CLS]", sep_token="[SEP]", mask_token="[MASK]", model_max_length=512)

cfg = BertConfig(vocab_size=fast.vocab_size, hidden_size=32, num_hidden_layers=2, num_attention_heads=2,
                 intermediate_size=64, max_position_embeddings=512)
for name, model in [("bi", BertModel(cfg)), ("ce", BertForSequenceClassification(BertConfig(**cfg.to_dict(), num_labels=1)))]:
    out = f"tiny_models/{name}"
    os.makedirs(out, exist_ok=True)
    model.save_pretrained(out)
    fast.save_pretrained(out)
print("tiny models written")
