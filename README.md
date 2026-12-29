# From Road Safety to Smarter AI

Two hands-on AI workshops for transport engineers and data scientists.

**Workshop guide** · [PDF for participants](docs/From_Road_Safety_to_Smarter_AI_Workshop_Guide.pdf) · [Editable Word version](docs/From_Road_Safety_to_Smarter_AI_Workshop_Guide.docx) · [Figures and source tables](docs/figures/README.md)

| Workshop | What you will do |
|---|---|
| [Case Study 1 — Predictive maintenance](#case-study-1--predictive-maintenance) | Predict rare truck failures using diffusion and cost-sensitive classification. |
| [Case Study 2 — Grounded and agentic RAG](#case-study-2--grounded-and-agentic-rag) | Build a language model application that answers questions using retrieved web documents. |

You can run either case study independently. **You do not need Ollama or a Firecrawl API key for Case Study 1.**

## Before you start (both workshops)

Python 3.11 is recommended. Extract the workshop ZIP and open a terminal in the directory that contains this README. Use the notebooks included with this guide so the code and figures match. Keep the folder structure intact.

Create a virtual environment using the Python 3.11 executable on your computer.

```bash
python -m venv .venv
```

Activate the environment with the command for your operating system.

- On macOS or Linux, run `source .venv/bin/activate`.
- In Windows Command Prompt, run `.venv\Scripts\activate.bat`.
- In Windows PowerShell, run `.\.venv\Scripts\Activate.ps1`.

Install the requirements for the case study you choose below. To install both at once, run `python -m pip install -r requirements.txt`. Start Jupyter with the same Python environment and open each notebook in its original directory.

## Case Study 1 — Predictive maintenance

We use the APS (Air Pressure System) Failure at Scania Trucks dataset to predict rare failures. Missing a failure is 50 times more costly than a false alarm in this exercise.

`Cost = 10 × FP + 500 × FN`

### Step 1. Download the data

**[Download the APS dataset (ZIP)](https://archive.ics.uci.edu/static/public/421/aps+failure+at+scania+trucks.zip)**

Alternatively, visit the [official UCI dataset page](https://archive.ics.uci.edu/dataset/421/aps%2Bfailure%2Bat%2Bscania%2Btrucks) and click **Download**.

1. Extract the downloaded ZIP file.
2. Inside the workshop repository, open `data/raw/` (create it if it does not exist).
3. Copy all three original files directly into that folder.

```text
data/
└── raw/
    ├── aps_failure_training_set.csv
    ├── aps_failure_test_set.csv
    └── aps_failure_description.txt
```

Do not rename the files, leave them inside a ZIP, or place them in an additional subfolder. Notebook 01 skips the 20 metadata rows in the UCI CSVs.

Cite the APS Failure at Scania Trucks dataset (2016), UCI Machine Learning Repository. [DOI: 10.24432/C51S51](https://doi.org/10.24432/C51S51).

### Step 2. Install the APS packages

Run these commands from the repository folder with your environment active.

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

### Step 4. Check your results

| Notebook | What to check |
|---|---|
| 01 | The two files under `data/processed/` have 60,000 and 16,000 rows. Each has 11 PCA columns and the class label. There are 1,000 training and 375 test failures. |
| 02 | The [K-means plot](outputs/figures/failure_kmeans_pca.png) projects two groups of 616 and 384 failures onto the first two components. The later average-linkage exercise checks that the weighted mean of its own cluster scores equals the overall silhouette score. |
| 03 | Look for a 58,000-row synthetic pool and an 11-row `diffusion_ks_<RUN_ID>.csv` in `outputs/tables/`. The matching plot appears in `outputs/figures/`. The checkpoint goes in `outputs/models/`. |
| 04 | Check which time-stamped pool the notebook loads. It uses the latest full pool from 03, so keep that file even if you saved the example augmented training set. Check the cost against the false positives and false negatives. |

The guide uses [saved results](docs/figures/README.md). Notebook 04 overwrites the two comparison CSVs and their cost charts in `outputs/`. Values from a fresh diffusion run can differ. The original comparison splits each dataset **after** augmentation. The validation samples can differ and can contain synthetic rows. Use a single real holdout selected before preprocessing and generation for a controlled experiment.

## Case Study 2 — Grounded and agentic RAG

In this workshop we use LLaMA, Firecrawl and Chroma to answer questions from retrieved web documents. No APS dataset or outputs from Case Study 1 are required.

### Step 1. Install the RAG packages

Install the Python packages in your active environment.

```bash
python -m pip install -r requirements-rag.txt
```

### Step 2. Set up Firecrawl

1. Sign up at [Firecrawl](https://www.firecrawl.dev/) and obtain an API key.
2. In the repository folder, copy `.env.example` to a new file named `.env`.
3. Open `.env` in a text editor and replace the placeholder with your own key.

```env
FIRECRAWL_API_KEY=fc-REPLACE_ME
```

Keep your key private. Never commit your `.env` file. Web search and scraping require internet access and can consume Firecrawl credits. Use public URLs and questions suitable for a web service.

### Step 3. Set up Ollama

Download and install [Ollama](https://ollama.com/download). Start Ollama (if it is not already running, use `ollama serve` in a separate terminal and keep it open).

Download both models in another terminal and confirm they appear in the local model list.

```bash
ollama pull llama3
ollama pull nomic-embed-text
ollama list
```

The initial model downloads require internet access and several GB of disk space. Inference runs locally.

### Step 4. Run the three notebooks in order

Start Jupyter in the repository folder with your environment active.

```bash
python -m notebook
```

Open [notebooks/agentic-search/](notebooks/agentic-search/) in Jupyter.

| Order | Notebook | What you will do |
|---|---|---|
| 1 | [Baseline URL RAG](notebooks/agentic-search/90_Llama_RAG_WebURL_TUTORIAL.ipynb) | Retrieve information from one web page and generate a grounded answer. |
| 2 | [Agentic RAG — search then scrape](notebooks/agentic-search/90_Llama_RAG_WebURL_TUTORIAL_AGENTIC.ipynb) | Search for additional sources when the initial context is insufficient. |
| 3 | [Agentic RAG — combined search and scrape](notebooks/agentic-search/91_Llama_RAG_Firecrawl_TUTORIAL_AGENTIC.ipynb) | Try an alternative that combines web search and scraping in one operation. |

Run each notebook from top to bottom. The two agentic variants are independent. You can skip the commented installation cells if you installed the requirements above. The Gradio interface at the end of each notebook is optional.

### Step 5. Check the retrieval log

1. Ask the baseline about the seed page. The default is the Wikipedia page about Ohiya. Inspect the retrieved text before trusting the answer.
2. Each agentic notebook starts with up to four chunks. With expansion enabled, a total below 1,500 characters triggers one web search. A second retrieval runs only if new chunks were indexed. Length alone says little about relevance.
3. To demonstrate expansion, run the optional `initial_k=1` example. It limits the first retrieval to one chunk of at most 800 characters. This can spend Firecrawl credits. The second retrieval still requests up to four chunks.
4. The two agentic notebooks store different collections and reuse indexed URLs. Change `PERSIST_DIR` and rerun the configuration and indexing cells to start fresh after changing the seed, splitting settings or embedding model.

### Optional Gradio demo

With Ollama running, start the interface from the repository folder.

```bash
python ui/search_demo.py
```

Compare the seed page, web search and combined modes. Inspect the sources and passages alongside each answer. The standalone demo builds a temporary index per request.

## Troubleshooting

- **Missing APS input.** Check that the UCI CSVs are directly inside `data/raw/` and that Jupyter opened the notebook from `notebooks/aps/`. Run 01 before 02 and 03, then run 03 before 04.
- **Import failure.** Check the notebook kernel, install the appropriate requirements in its environment and restart the kernel.
- **No RAG answer.** Check that Ollama is running and both models appear in `ollama list`. Check your key in the local `.env` file, the available credits and whether the source page is accessible.
- **Unexpected results.** Compare the time stamp in Notebook 04 with the pool created by 03. For RAG, inspect the retrieved sources and use a new index directory if you need a clean run.

## Contact

- Rula A — rula.awad@gmail.com
- Janine - runine.away@gmail.com
- Mona J — m.jaber@qmul.ac.uk
