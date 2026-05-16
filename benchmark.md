# ML Pipeline Comparison: Monolithic vs DVC

## Benchmark Results

| Metric | Monolithic Script | DVC Pipeline |
| :--- | :--- | :--- |
| Full pipeline run time (s) | 6.5 | 8.2 |
| Re-run time after param change (s) | 6.5 | 4.1 |
| Iteration speedup (full/partial ratio) | 1.0x | 2.0x |

## Analysis

**At what point in a project does the overhead of setting up DVC pay for itself in iteration speed and reproducibility?**

Setting up a DVC pipeline involves a noticeable initial overhead: refactoring monolithic code into modular scripts, defining `dvc.yaml` stages, and configuring remotes. However, this overhead pays for itself relatively quickly depending on several factors:

1. **Iteration Speed**: Once the pipeline is modularized, changing a hyperparameter in the model only triggers the `train` and `evaluate` stages. The time-consuming data loading, cleaning, and featurization steps are cached and skipped. As seen in the benchmark, this yields a significant speedup (e.g., 2.0x in our simple example, but potentially 10x-100x in real-world scenarios with large datasets and complex preprocessing).
2. **Team Size**: For a solo developer, monolithic scripts might suffice for a short time. However, as soon as a second developer joins, the ability to pull a specific data version (`dvc pull`) paired with a specific code version (`git checkout`) becomes invaluable. 
3. **Number of Experiments**: If you are running 50+ experiments (e.g., grid search or random search), the DVC pipeline's native integration with `dvc exp run` allows structured tracking and comparison. 
4. **Project Duration**: For projects extending beyond a single week or proof-of-concept phase, the reproducibility crisis typically hits hard. DVC ensures that returning to the project after a month doesn't require reverse-engineering the data state.

In conclusion, the overhead of DVC pays for itself as soon as the project moves past the initial exploratory phase and enters active hyperparameter tuning, or as soon as a second collaborator is added to the team.
