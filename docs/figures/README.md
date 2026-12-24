# Workshop figure sources

The [workshop guide](../From_Road_Safety_to_Smarter_AI_Workshop_Guide.pdf) uses the examples below. These copies preserve the historical comparisons when Notebook 04 writes new results.

| Figure | Source | Interpretation |
|---|---|---|
| 1 | [APS workflow](aps_workflow.png) | Notebook 02 is diagnostic. The baseline and augmented datasets each receive their own validation split. |
| 2 | [K-means projection](../../outputs/figures/failure_kmeans_pca.png) | Notebook 02 fits two clusters to all 11 PCA components of the 1,000 real failures. The chart shows only the first two components. The separate average-linkage exercise has its own labels. |
| 3 | [KS chart](ks_reference.png) and [component statistics](ks_reference.csv) | An independent NumPy diffusion example compares 1,000 real with 58,000 generated failures. The largest gap is on pc_5. |
| 4 | [Earlier demo](archived_demo_results.csv) | The [archived table](https://github.com/rulala/ieee-diffusion-demo/blob/archive-before-workshop-cleanup/report/tables/demo_results.csv) uses a fixed C of 0.02 for three models. |
| 5 | [Sample-count sweep](../../outputs/tables/diffusion_tuning_results.csv) | The three plotted costs come from the plain baseline and the two runs adding 75 failures. |
| 6 | [Saved tuned comparison](saved_experiment_results.csv) | The tuned baseline cost 17,530 and diffusion cost 19,680. Notebook 04 saves a [tuned cost chart](../../outputs/figures/tuned_cost_comparison.png). The [separate demonstration](saved_demo_results.csv) uses an untuned baseline at threshold 0.5 and saves its [own chart](../../outputs/figures/cost_comparison.png). |
| 7 | [Baseline RAG](rag_baseline.png) | The retriever draws on one indexed page. |
| 8 | [Agentic expansion](rag_expansion.png) | With expansion enabled, fewer than 1,500 retrieved characters trigger search. New chunks trigger one more retrieval. |

## Repeating the Figure 3 example

After Notebook 01, run this command from the repository root using the APS environment.

```bash
python docs/figures/reproduce_ks_example.py
```

The [example script](reproduce_ks_example.py) runs 500 epochs with 50 diffusion steps and seed 42. Compare `outputs/tables/ks_numpy_example.csv` with the reference above. PCA inputs and numerical libraries can change the exact values. This script saves only statistics and leaves the PyTorch training pool untouched.

For your own experiment, run Notebook 03. Its final cell calculates and plots the two-sample KS statistic for each component using that run's pool. The NumPy and PyTorch random streams differ. Use the time stamp to match your chart and CSV to the pool selected by Notebook 04.

## Interpreting the costs

Compute each cost as `10 × FP + 500 × FN`. Compare models within a single table. In Figure 6, diffusion saved 850 units through 85 fewer false alarms and added 3,000 units through six extra missed failures. The resulting increase was 2,150 units. The historical validation sets differ across augmentation targets, so this example cannot establish a general advantage for either method.
