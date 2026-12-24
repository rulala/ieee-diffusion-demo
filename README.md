# From Road Safety to Smarter AI

Two hands-on AI workshops for transport engineers and data scientists.

| Workshop | What you will do |
|---|---|
| [Case Study 1 — Predictive maintenance](#case-study-1--predictive-maintenance) | Predict rare truck failures using diffusion and cost-sensitive classification. |
| [Case Study 2 — Grounded and agentic RAG](#case-study-2--grounded-and-agentic-rag) | Build a language model application that answers questions using retrieved web documents. |

Follow Case Study 1 first, then Case Study 2. They are independent: you can also run either on its own. **You do not need Ollama or a Firecrawl API key for Case Study 1.**

## Before you start (both workshops)

Install Python 3.10 or 3.11. Download the repository using [Code → Download ZIP](https://github.com/rulala/ieee-diffusion-demo/archive/refs/heads/main.zip), then extract it. Or, if you use Git:

```bash
git clone https://github.com/rulala/ieee-diffusion-demo.git
cd ieee-diffusion-demo
```

Open a terminal in the extracted repository folder (the folder containing this README). Create a Python environment:

```bash
python -m venv .venv
```

Activate it using the command for your operating system:

- macOS/Linux: `source .venv/bin/activate`
- Windows Command Prompt: `.venv\Scripts\activate.bat`
- Windows PowerShell: `.\.venv\Scripts\Activate.ps1`

Follow the installation instructions for your chosen case study below. Keep the original folder structure: the notebooks use relative file paths.

## Case Study 1 — Predictive maintenance

We use the APS (Air Pressure System) Failure at Scania Trucks dataset to predict rare failures. Missing a failure is 50 times more costly than a false alarm in this exercise:

`Cost = 10 × FP + 500 × FN`

### Step 1. Download the data

**[Download the APS dataset (ZIP, approximately 54 MB)](https://archive.ics.uci.edu/static/public/421/aps+failure+at+scania+trucks.zip)**

Alternatively, visit the [official UCI dataset page](https://archive.ics.uci.edu/dataset/421/aps%2Bfailure%2Bat%2Bscania%2Btrucks) and click **Download**.

1. Extract the downloaded ZIP file.
2. Inside the workshop repository, open `data/raw/` (create it if it does not exist).
3. Copy the following three files directly into that folder:

```text
data/
└── raw/
    ├── aps_failure_training_set.csv
    ├── aps_failure_test_set.csv
    └── aps_failure_description.txt
```

Do not rename the files, leave them inside a ZIP, or place them in an additional subfolder. Use the original UCI CSVs; the first notebook skips their 20 metadata rows.

Dataset citation: APS Failure at Scania Trucks (2016), UCI Machine Learning Repository. [DOI: 10.24432/C51S51](https://doi.org/10.24432/C51S51).

### Step 2. Install the APS packages

In your activated environment, from the repository folder:

```bash
python -m pip install -r requirements-aps.txt
python -m notebook
```

### Step 3. Run the four notebooks in order

Open [notebooks/aps/](notebooks/aps/) in Jupyter. Run the cells from top to bottom and finish each notebook before starting the next.

| Order | Notebook | What you will do | Approx. code runtime |
|---|---|---|---|
| 1 | [Preprocessing and PCA](notebooks/aps/01_DataExploration_Preprocessing_TUTORIAL.ipynb) | Clean sensor data and save PCA features. | 5–15 min |
| 2 | [Failure clustering](notebooks/aps/02_Failure_Clustering_TUTORIAL.ipynb) | Explore groups of failure samples. | 3–10 min |
| 3 | [Diffusion augmentation](notebooks/aps/03_Diffusion_Minority_Augmentation_TUTORIAL.ipynb) | Generate synthetic failure samples. | 10–25 min |
| 4 | [Cost-sensitive evaluation](notebooks/aps/04_Cost_Sensitive_Evaluation_TUTORIAL.ipynb) | Compare classifiers and select decision thresholds. | 5–15 min |

Allow additional time for discussion. Runtime varies with hardware.

Keep the generated files: later notebooks need the earlier outputs. Processed data is saved under `data/processed/`; figures, tables and model checkpoints go under `outputs/`.

**Finished?** You can now move on to Case Study 2.

## Case Study 2 — Grounded and agentic RAG

In this workshop we use LLaMA, Firecrawl and Chroma to answer questions from retrieved web documents. No APS dataset or outputs from Case Study 1 are required.

### Step 1. Install the RAG packages

In your activated environment, from the repository folder:

```bash
python -m pip install -r requirements-rag.txt
```

### Step 2. Set up Firecrawl

1. Sign up at [Firecrawl](https://www.firecrawl.dev/) and obtain an API key.
2. In the repository folder, copy `.env.example` to a new file named `.env`.
3. Open `.env` in a text editor and replace the placeholder with your own key:

```env
FIRECRAWL_API_KEY=fc-REPLACE_ME
```

Keep your key private. Never commit your `.env` file. Internet access is required for web search and scraping.

### Step 3. Set up Ollama

Download and install [Ollama](https://ollama.com/download). Start Ollama (if it is not already running, use `ollama serve` in a separate terminal and keep it open).

In another terminal, download the two models:

```bash
ollama pull llama3
ollama pull nomic-embed-text
```

The initial model downloads require internet access and several GB of disk space. Inference runs locally.

### Step 4. Run the three notebooks in order

From the repository folder, in your activated environment:

```bash
python -m notebook
```

Open [notebooks/agentic-search/](notebooks/agentic-search/) in Jupyter.

| Order | Notebook | What you will do |
|---|---|---|
| 1 | [Baseline URL RAG](notebooks/agentic-search/90_Llama_RAG_WebURL_TUTORIAL.ipynb) | Retrieve information from one web page and generate a grounded answer. |
| 2 | [Agentic RAG — search then scrape](notebooks/agentic-search/90_Llama_RAG_WebURL_TUTORIAL_AGENTIC.ipynb) | Search for additional sources when the initial context is insufficient. |
| 3 | [Agentic RAG — combined search and scrape](notebooks/agentic-search/91_Llama_RAG_Firecrawl_TUTORIAL_AGENTIC.ipynb) | Try an alternative that combines web search and scraping in one operation. |

Run each notebook from top to bottom. The last two are independent variations on the first, so their order is recommended for learning rather than a data dependency. The final Gradio interface is optional; stop its cell when you finish exploring it. Runtime depends on web retrieval and local model speed.

### Optional: try the demo without opening a notebook

From the repository folder, with Ollama running:

```bash
python ui/search_demo.py
```

Ask a question, choose a retrieval mode and inspect the answer, sources and retrieved passages. See the [demo guide](ui/README.md).

## Workshop materials and help

- [Workshop report and documentation](docs/)
- [Detailed notebook guide](notebooks/README.md)
- [Output file locations](docs/OUTPUT_CONVENTIONS.md)
- [Firecrawl implementation notes](README_FIRECRAWL_ONLY.md)
- [Advanced research directions](docs/ADVANCED_RESEARCH_DIRECTIONS.md)
- [Release checklist](docs/SENDOUT_CHECKLIST.md)

If an APS file is not found, check that the original CSVs are directly inside `data/raw/` and that the notebook is running from `notebooks/aps/`. If a RAG notebook fails, check that Ollama is running, both models are available and the Firecrawl key is set. The full-repository setup checker (`python scripts/check_setup.py`) expects the combined dependencies and RAG configuration; it is not required for the APS-only workshop.

## Contact

- Rula Awad — rula.awad@gmail.com
- Mona Jaber — m.jaber@qmul.ac.uk
