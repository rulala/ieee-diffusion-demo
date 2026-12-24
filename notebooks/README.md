# Workshop notebooks

Start with the [main workshop README](../README.md) for installation and dataset download instructions.

## Case Study 1 — Predictive maintenance

[Download the APS dataset and follow the setup instructions](../README.md#case-study-1--predictive-maintenance).

Run these notebooks from top to bottom, in order. Keep the generated files between notebooks.

| Step | Notebook | Approx. runtime |
|---|---|---|
| 1 | [Preprocessing and PCA](aps/01_DataExploration_Preprocessing_TUTORIAL.ipynb) | 5–15 min |
| 2 | [Failure clustering](aps/02_Failure_Clustering_TUTORIAL.ipynb) | 3–10 min |
| 3 | [Diffusion augmentation](aps/03_Diffusion_Minority_Augmentation_TUTORIAL.ipynb) | 10–25 min |
| 4 | [Cost-sensitive evaluation](aps/04_Cost_Sensitive_Evaluation_TUTORIAL.ipynb) | 5–15 min |

## Case Study 2 — Grounded and agentic RAG

[Follow the Firecrawl and Ollama setup instructions](../README.md#case-study-2--grounded-and-agentic-rag). No APS data is required.

| Step | Notebook |
|---|---|
| 1 | [Baseline URL RAG](agentic-search/90_Llama_RAG_WebURL_TUTORIAL.ipynb) |
| 2 | [Agentic RAG — search then scrape](agentic-search/90_Llama_RAG_WebURL_TUTORIAL_AGENTIC.ipynb) |
| 3 | [Agentic RAG — combined search and scrape](agentic-search/91_Llama_RAG_Firecrawl_TUTORIAL_AGENTIC.ipynb) |

The last two notebooks are alternative implementations, not dependent on one another. Runtime varies with network and hardware.

[Return to the workshop README](../README.md).
