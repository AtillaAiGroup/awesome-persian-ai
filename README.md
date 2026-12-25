# Awesome Persian AI [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of resources for **Persian (Farsi) AI** — NLP toolkits, LLMs, embeddings, datasets, speech, OCR/document AI, papers and communities. منابع هوش مصنوعی فارسی

**125 verified entries.** Every link was checked live on 2026-12-13 (GitHub/Hugging Face APIs + HTTP); dead links were dropped, not listed. Star/download counts are snapshots from that date. A [link-check CI](.github/workflows/link-check.yml) re-verifies the list weekly — if a link dies, it gets fixed or removed.

Maintained by [AtillAI](https://atillai.ir) (Tabriz, Iran). Our own projects are quarantined in the clearly-labelled [By AtillAI](#by-atillai-آتیلا) section at the end; everything above it is community work we use and recommend. Contributions welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

![125 verified entries by category](docs/assets/results.svg)

![How this list stays honest: discover, verify live, curate, weekly re-check](docs/assets/architecture.svg)

*Charts are generated from the list itself — counts are parsed from the entries above, never hand-typed: `python scripts/make_visuals.py`.*

## Contents

- [Toolkits & Libraries](#toolkits--libraries) (18)
- [LLMs & Language Models](#llms--language-models) (16)
- [Embeddings & Retrieval](#embeddings--retrieval) (7)
- [Datasets — Text & NLP](#datasets--text--nlp) (23)
- [Speech — ASR & TTS](#speech--asr--tts) (13)
- [OCR & Document AI](#ocr--document-ai) (16)
- [Papers & Benchmarks](#papers--benchmarks) (9)
- [Applications & Agents](#applications--agents) (1)
- [Communities & Learning](#communities--learning) (10)
- [By AtillAI (آتیلا)](#by-atillai-آتیلا) (13)
- [Contributing](#contributing)
- [License](#license)

## Toolkits & Libraries

- [Hazm (هضم)](https://github.com/roshan-research/hazm) - Persian NLP toolkit: normalization, tokenization, stemming, lemmatization, POS tagging, chunking, dependency parsing, embeddings.
- [Hezar (هزار)](https://github.com/hezarai/hezar) - All-in-one AI library for Persian: text, speech, OCR, image captioning; Hugging Face integration. `⭐ 1,021 · Apache-2.0 · Python`
- [DadmaTools (دادماتولز)](https://github.com/Dadmatech/DadmaTools) - Persian NLP pipelines: NER, POS, dependency/constituency parsing, informal-to-formal, kasreh-ezafe detection.
- [Parsivar (پارسی‌ور)](https://github.com/ICTRC/Parsivar) - Persian language processing toolkit: normalization, tokenization, stemming, POS, dependency parsing, spell checking.
- [Shekar (شکر)](https://github.com/amirivojdan/shekar) - Lightweight Persian NLP library: normalization, tokenization, POS, NER, embeddings, spell checking.
- [virastar (ویراستار)](https://github.com/aziz/virastar) - Persian text cleaning/editing (JavaScript): ZWNJ, punctuation, digits, quotes.
- [Perstem](https://github.com/jonsafari/perstem) - Persian stemmer, morphological analyzer, transliterator, partial POS tagger.
- [Perke](https://github.com/AlirezaTheH/perke) - Persian keyphrase extraction with modular pipeline.
- [ParsiAnalyzer](https://github.com/NarimanN2/ParsiAnalyzer) - Persian analyzer plugin for Elasticsearch.
- [jalaali-js](https://github.com/jalaali/jalaali-js) - Jalali (Persian) calendar conversion for JavaScript.
- [khayyam](https://github.com/pylover/khayyam) - Python Jalali date/time library.
- [persian-reshaper](https://github.com/mpcabd/python-arabic-reshaper) - Arabic/Persian text reshaping for rendering in non-bidi environments.
- [python-bidi](https://github.com/MeirKriheli/python-bidi) - Unicode bidirectional algorithm implementation (RTL text).
- [hazm (PyPI)](https://pypi.org/project/hazm/) - Hazm package on PyPI.
- [hezar (PyPI)](https://pypi.org/project/hezar/) - Hezar package on PyPI.
- [Stanza (Persian)](https://stanfordnlp.github.io/stanza/) - Stanford NLP pipeline with Persian models (tokenize, POS, lemma, parse).
- [UD Persian PerDT](https://github.com/UniversalDependencies/UD_Persian-PerDT) - Universal Dependencies Persian treebank.
- [UD Persian Seraji](https://github.com/UniversalDependencies/UD_Persian-Seraji) - Universal Dependencies Persian Seraji treebank.

## LLMs & Language Models

- [ParsBERT (پارس‌برت)](https://github.com/hooshvare/ParsBERT) - Monolingual Persian BERT pretrained on 1.3B words; sentiment, classification, NER baselines.
- [ParsBERT model (HF)](https://huggingface.co/HooshvareLab/bert-fa-base-uncased) - ParsBERT v2 weights on Hugging Face. `⬇ 2,761`
- [PersianMind](https://huggingface.co/universitytehran/PersianMind-v1.0) - Persian instruction-tuned LLM (LLaMA-2 7B base, expanded Persian vocabulary) by University of Tehran. `⬇ 164`
- [Dorna (درنا)](https://huggingface.co/PartAI/Dorna-Llama3-8B-Instruct) - Persian instruction LLM based on Llama-3 8B by Part AI. `⬇ 33`
- [Dorna2](https://huggingface.co/PartAI/Dorna2-Llama3.1-8B-Instruct) - Second-generation Persian instruction LLM (Llama-3.1 8B). `⬇ 93`
- [Maral (مارال)](https://huggingface.co/MaralGPT/Maral-7B-alpha-1) - Persian LLM (7B) by MaralGPT. `⬇ 68`
- [GPT2-Persian](https://huggingface.co/bolbolzaban/gpt2-persian) - Persian GPT-2 language model. `⬇ 1,080`
- [mGPT Persian](https://huggingface.co/ai-forever/mGPT-1.3B-persian) - Multilingual GPT fine-tuned for Persian (1.3B). `⬇ 134`
- [ALBERT-Persian](https://huggingface.co/m3hrdadfi/albert-fa-base-v2) - Persian ALBERT base model. `⬇ 240`
- [ParsBigBird](https://huggingface.co/SajjadAyoubi/distil-bigbird-fa-zwnj) - Persian BigBird for long-range sequences. `⬇ 38`
- [XLM-RoBERTa base](https://huggingface.co/FacebookAI/xlm-roberta-base) - Multilingual encoder covering Persian; strong baseline. `⬇ 7,763,407`
- [mT5 base](https://huggingface.co/google/mt5-base) - Multilingual T5 covering Persian. `⬇ 23,731`
- [Persian models collection (HF)](https://huggingface.co/collections/masoudmarandi/persian-models) - Large community collection of Persian models on Hugging Face.
- [Qwen2.5 7B Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) - Multilingual LLM with strong Persian support. `⬇ 5,073,359`
- [Gemma 2 9B IT](https://huggingface.co/google/gemma-2-9b-it) - Multilingual instruction model incl. Persian. `⬇ 471,435`
- [Llama 3.1 8B Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct) - Base of Dorna2; multilingual incl. Persian. `⬇ 3,517,310`

## Embeddings & Retrieval

- [Noql embeddings](https://huggingface.co/shekar-ai) - Shekar AI Persian text embedding models (FaMTEB-evaluated).
- [multilingual-e5-large](https://huggingface.co/intfloat/multilingual-e5-large) - Multilingual embeddings incl. Persian; widely used for Persian RAG. `⬇ 8,097,231`
- [BGE-M3](https://huggingface.co/BAAI/bge-m3) - Multilingual dense/sparse/ColBERT embeddings incl. Persian. `⬇ 36,834,635`
- [LaBSE](https://huggingface.co/sentence-transformers/LaBSE) - Language-agnostic sentence embeddings incl. Persian. `⬇ 929,918`
- [fastText Persian vectors](https://fasttext.cc/docs/en/crawl-vectors.html) - Pretrained Persian word vectors (Common Crawl + Wikipedia).
- [Persian Wikipedia Corpus & embeddings](https://github.com/Text-Mining/Persian-Wikipedia-Corpus) - Persian Wikipedia corpus with GloVe/fastText/word2vec models.
- [paraphrase-multilingual-MiniLM](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2) - Multilingual sentence embeddings incl. Persian. `⬇ 23,247,572`

## Datasets — Text & NLP

- [ParsiNLU](https://github.com/persiannlp/parsinlu) - Persian NLU benchmark suite: entailment, multiple-choice, sentiment, translation, etc.
- [ParsBench](https://github.com/ParsBench/ParsBench) - Persian LLM benchmark/leaderboard based on localized datasets.
- [MELAC](https://huggingface.co/spaces/opll-org/Open-Persian-LLM-Leaderboard) - Open Persian LLM Leaderboard (culture-aligned evaluation).
- [FarsTail](https://github.com/dml-qom/FarsTail) - Persian natural language inference dataset.
- [ArmanPersoNERCorpus](https://github.com/HaniehP/PersianNER) - Persian NER corpus: 250K tokens, 7,682 sentences, IOB tags.
- [Persian NER (Text-Mining)](https://github.com/Text-Mining/Persian-NER) - Persian named-entity recognition resources.
- [LSCP](https://hdl.handle.net/11234/1-3195) - Large-Scale Colloquial Persian: 120M sentences from tweets with annotations.
- [Shiraz corpus](https://shekar.ai/projects/shiraz) - Quality-filtered Persian web corpus with synthetic retrieval queries.
- [PersianMedQA](https://arxiv.org/abs/2506.00250) - 20,785 expert-validated Persian medical MCQs benchmark (LREC 2026).
- [Basalam dataset](https://huggingface.co/RadeAI) - Persian e-commerce datasets for LLM fine-tuning (RadeAI).
- [XL-Sum Persian](https://huggingface.co/datasets/hezarai/xlsum-fa) - Persian summarization dataset (Hezar). `⬇ 683`
- [Flickr30k-fa](https://huggingface.co/datasets/hezarai/flickr30k-fa) - Persian image-caption dataset (Hezar). `⬇ 2,198`
- [Sentiment DKSF](https://huggingface.co/datasets/hezarai/sentiment-dksf) - Persian sentiment dataset (Hezar). `⬇ 818`
- [OPUS Persian corpora](https://opus.nlpl.eu/) - Open parallel corpora incl. Persian (OPUS).
- [Tatoeba Persian](https://tatoeba.org/en/sentences/search?from=fas) - Crowdsourced Persian sentences with translations.
- [OSCAR Persian](https://huggingface.co/datasets/oscar-corpus/OSCAR-2301) - Multilingual web corpus incl. Persian. `⬇ 3,073`
- [CulturaX](https://huggingface.co/datasets/uonlp/CulturaX) - Cleaned multilingual corpus incl. Persian. `⬇ 70,062`
- [CC-100 Persian](https://huggingface.co/datasets/cc100) - CC-100 monolingual corpora incl. fa.
- [Persian Wikipedia dump](https://dumps.wikimedia.org/fawiki/) - Persian Wikipedia database dumps.
- [Ganjoor (گنجور)](https://github.com/ganjoor) - Persian classical poetry corpus and tools.
- [FLORES-200](https://huggingface.co/datasets/facebook/flores) - Multilingual MT benchmark incl. Persian (fas_Arab). `⬇ 10,040`
- [XNLI Persian](https://huggingface.co/datasets/facebook/xnli) - Cross-lingual NLI incl. Persian. `⬇ 232,079`
- [MMLU (multilingual)](https://huggingface.co/datasets/openai/MMMLU) - Multilingual MMLU incl. Persian. `⬇ 28,555`

## Speech — ASR & TTS

- [Neyshekar (نیشکر)](https://github.com/amirivojdan/neyshekar) - Open Persian read-speech corpus (CC0), ~99 hours in v6.
- [Common Voice Persian](https://commonvoice.mozilla.org/fa) - Mozilla Common Voice Persian dataset and contribution portal.
- [FLEURS](https://huggingface.co/datasets/google/fleurs) - Multilingual speech dataset incl. fa_ir read speech. `⬇ 327,885`
- [Whisper large-v3 Persian (CV17)](https://huggingface.co/MohammadGholizadeh/whisper-large-v3-persian-common-voice-17) - Whisper large-v3 fine-tuned on Persian Common Voice 17.
- [Whisper turbo Persian](https://huggingface.co/majidsajadipanah/whisper-large-v3-turbo-persian) - Whisper large-v3-turbo fine-tuned for Persian (~260h open data).
- [BuzzASR Persian](https://huggingface.co/BuzzASR/persian) - Monolingual Persian ASR fine-tuned from Whisper large-v3. `⬇ 1,435`
- [SpeechBrain Whisper fa](https://huggingface.co/speechbrain/asr-whisper-medium-commonvoice-fa) - Whisper-medium fine-tuned on Persian Common Voice (SpeechBrain). `⬇ 19`
- [wav2vec2 XLSR Persian](https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-persian) - wav2vec2 XLS-R fine-tuned for Persian ASR. `⬇ 61,718`
- [Mana-TTS dataset](https://huggingface.co/datasets/MahtaFetrat/Mana-TTS) - Persian TTS dataset (formal read speech). `⬇ 3,742`
- [MMS](https://huggingface.co/facebook/mms-1b-all) - Massively Multilingual Speech incl. Persian ASR/TTS. `⬇ 314,871`
- [VoxLingua107](https://huggingface.co/datasets/TalTechNLP/voxlingua107) - Spoken language recognition incl. Persian. `⬇ 131`
- [Coqui TTS](https://github.com/coqui-ai/TTS) - TTS toolkit; Persian models fine-tunable.
- [Piper TTS voices](https://github.com/rhasspy/piper) - Fast local TTS with community voices.

## OCR & Document AI

- [Hezar CRNN OCR fa](https://huggingface.co/hezarai/crnn-base-fa-v2) - Persian OCR recognizer (CRNN) by Hezar. `⬇ 1,027`
- [Hezar CRAFT text detection](https://huggingface.co/hezarai/CRAFT) - Scene-text detection for Persian OCR pipelines. `⬇ 299`
- [Persian license plate OCR](https://huggingface.co/hezarai/crnn-fa-license-plate-recognition-v2) - Persian license-plate recognition model. `⬇ 1,725`
- [Persian license plate dataset](https://huggingface.co/datasets/hezarai/persian-license-plate-v1) - Persian license-plate OCR dataset. `⬇ 970`
- [FATR / FATDR](https://github.com/zobeirraisi/FATDR) - Persian scene-text recognition dataset + FATR-Synth (200K synthetic word images).
- [DastKhat (دستخط)](https://github.com/AmirRezaFarahmand/DastKhat) - Open Persian handwritten sentence dataset for OCR/HTR.
- [Persian Pixel](https://huggingface.co/datasets/Omarrran/Persian_Pixel) - Large synthetic Persian OCR dataset (343K image–text pairs). `⬇ 131`
- [Arshasb](https://github.com/persiandataset/Arshasb) - Persian OCR dataset with word-level annotated pages.
- [Persian historical docs OCR](https://github.com/iarata/persian-docs-ocr) - Few-shot character recognition for Persian historical documents.
- [HPMD](https://github.com/saeed5959/persian_handwritten_dataset) - Historical Persian manuscript dataset with line-level annotation.
- [Tesseract fas](https://github.com/tesseract-ocr/tessdata) - Tesseract traineddata incl. Persian (fas).
- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) - OCR toolkit with Persian/Arabic-script models.
- [EasyOCR](https://github.com/JaidedAI/EasyOCR) - OCR library supporting Persian (fa). `⭐ 30,214 · Apache-2.0 · Python`
- [TrOCR](https://huggingface.co/microsoft/trocr-base-handwritten) - Transformer OCR; fine-tunable for Persian handwriting. `⬇ 92,768`
- [Surya OCR](https://github.com/VikParuchuri/surya) - Multilingual OCR/layout incl. Persian script.
- [docTR](https://github.com/mindee/doctr) - Document OCR library (extensible to Persian). `⭐ 6,462 · Apache-2.0 · Python`

## Papers & Benchmarks

- [ParsBERT paper](https://arxiv.org/abs/2005.12515) - ParsBERT: Transformer-based Model for Persian Language Understanding (2020).
- [ParsiNLU paper](https://arxiv.org/abs/2104.04561) - ParsiNLU: A Suite of Language Understanding Challenges for Persian.
- [PersianMind paper](https://arxiv.org/abs/2401.06466) - PersianMind: A Cross-Lingual Persian-English LLM.
- [Hezar paper](https://arxiv.org/abs/2310.10471) - Hezar: an all-in-one AI library for Persian.
- [DadmaTools paper](https://arxiv.org/abs/2204.07849) - DadmaTools: a Python NLP library for Persian.
- [Hazm paper](https://www.roshan-ai.ir/) - Hazm Persian NLP toolkit (Roshan AI).
- [Neyshekar paper](https://arxiv.org/abs/2609.14542) - Neyshekar: an open Persian read-speech corpus for ASR.
- [Persian QA review](https://doi.org/10.1007/s10462-025-11122-z) - A review on Persian question answering systems (2025).
- [MELAC paper](https://aclanthology.org/2025.ijcnlp-long.105/) - Massive Evaluation of LLMs with Alignment of Culture in Persian.

## Applications & Agents

- [jemIRAN Agent (جمیران ایجنت)](https://github.com/alizlfghri-13771206/jemIRAN-Agent) - Open-source (MIT) coding agent for Windows with a Persian, right-to-left interface and Persian documentation; works with the user's own OpenAI-compatible or Anthropic API keys.

## Communities & Learning

- [awesome-nlp (Persian section)](https://github.com/keon/awesome-nlp) - Curated NLP list with a Persian section.
- [HezarAI (HF org)](https://huggingface.co/hezarai) - Hezar models and datasets on Hugging Face.
- [PartAI (HF org)](https://huggingface.co/PartAI) - Part AI Persian models on Hugging Face.
- [HooshvareLab (HF org)](https://huggingface.co/HooshvareLab) - Hooshvare Lab Persian models on Hugging Face.
- [Shekar AI](https://shekar.ai/) - Open Persian NLP initiative: library, speech data, corpus, embeddings.
- [Roshan AI](https://www.roshan-ai.ir/) - Roshan AI — Hazm maintainers.
- [Persian NLP (HF org)](https://huggingface.co/persiannlp) - ParsiNLU models on Hugging Face.
- [Great DL Tutorials — Persian NLP](https://github.com/ahkarami/Great-Deep-Learning-Tutorials/blob/master/NLP.md) - Curated Persian NLP libraries, datasets and models.
- [Hugging Face Persian models](https://huggingface.co/models?language=fa) - All Persian-language models on Hugging Face.
- [Hugging Face Persian datasets](https://huggingface.co/datasets?language=fa) - All Persian-language datasets on Hugging Face.

## By AtillAI (آتیلا)

> ⚠️ These are **our own** open-source projects (MIT), listed separately so the rest of the list stays impartial.

- [persian-rag-toolkit](https://github.com/AtillaAiGroup/persian-rag-toolkit) - Persian RAG toolkit: normalization, ZWNJ tokenization, BM25 + hybrid retrieval, cited answers.
- [document-ai-fa](https://github.com/AtillaAiGroup/document-ai-fa) - Persian Document AI: OCR cleanup, Jalali dates, تومان amounts, national-code/sheba validation.
- [persian-name-intelligence](https://github.com/AtillaAiGroup/persian-name-intelligence) - Persian name gender/origin inference with honest held-out metrics.
- [tabular-ml-benchmark-fa](https://github.com/AtillaAiGroup/tabular-ml-benchmark-fa) - Rigorous tabular ML benchmarking: nested CV, calibration, McNemar, bootstrap CIs.
- [persian-rag-demo](https://github.com/AtillaAiGroup/persian-rag-demo) - BM25-from-scratch Persian RAG demo with verbatim cited answers.
- [contract-analyzer-fa](https://github.com/AtillaAiGroup/contract-analyzer-fa) - Persian contract clause/risk analyzer (transparent rule-based).
- [invoice-ocr-fa](https://github.com/AtillaAiGroup/invoice-ocr-fa) - Persian invoice OCR-text extraction with arithmetic cross-checks.
- [medical-ai-stats-fa](https://github.com/AtillaAiGroup/medical-ai-stats-fa) - Medical AI evaluation statistics: AUC, calibration, DeLong, decision curves.
- [disease-diagnosis-ml](https://github.com/AtillaAiGroup/disease-diagnosis-ml) - Disease-diagnosis ML pipeline with model card (synthetic demo data).
- [deep-learning-fa](https://github.com/AtillaAiGroup/deep-learning-fa) - MLP from scratch with hand-written backprop and gradient checking.
- [reinforcement-learning-fa](https://github.com/AtillaAiGroup/reinforcement-learning-fa) - Bandits with regret analysis + Q-learning gridworld.
- [data-science-toolkit-fa](https://github.com/AtillaAiGroup/data-science-toolkit-fa) - Persian-aware EDA toolkit: Jalali dates, profiling, reports.
- [AtillAI website](https://atillai.ir) - AtillAI — Persian AI products and services (Tabriz, Iran).

## Contributing

Found a great Persian AI resource, or a dead link? See [CONTRIBUTING.md](CONTRIBUTING.md). One resource per PR, link must be alive (`python scripts/check_links.py`), descriptions honest and factual.

## License

[CC0 1.0](LICENSE) — this list is public domain. Each linked resource keeps its own license; check before use.
