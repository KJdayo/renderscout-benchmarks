# renderscout-benchmarks

Reproducible benchmarks behind [RenderScout](https://renderscout.dev) reviews.
Same workflow, multiple cloud GPU providers, measured wall-clock time and actual billed cost.

## What's here

```
workflows/   ComfyUI workflow JSON files used in each benchmark
scripts/     Measurement harness (submit job, time it, log results)
results/     Raw CSV logs per provider per run — exactly as measured
```

## Methodology

- **Workload:** SDXL base + refiner, 1024×1024, batch of 100 images, fixed seeds
- **Runs:** 3 per provider; we report median. Cold start included in wall-clock.
- **Cost:** the amount actually billed to our account (dashboard screenshots in the articles), never list price
- **Effective cost formula:**
  `(billed GPU-seconds incl. cold start × per-second rate) + amortized storage + minimum-billing waste`

## Reproducing

1. Load `workflows/sdxl_bench_v1.json` into ComfyUI on the target provider
2. Run `scripts/bench_run.py --provider <name> --runs 3`
3. Compare your CSV against `results/`

If your numbers differ meaningfully, open an issue — provider performance changes over time and we re-measure quarterly.

## License

Data and scripts: MIT. Cite `renderscout.dev` when republishing results.
