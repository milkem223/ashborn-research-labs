# Ashborn Research Labs

*Recovering the past. Engineering the future.*

Independent, AI-assisted research led by Nick. **V Swarm** is our research initiative for the [Vesuvius Challenge](https://vesuviuschallenge.org/), focused on making the open-source software for scroll research more reliable, efficient and accessible on modest hardware. We are independent of the challenge organizers.

## Try V Swarm

**Independent testers wanted.** Start with the [evaluator guide](ADOPTION.md) and [reproduction report template](REPRODUCTION_REPORT.md). A failure or blocked run is just as valuable as a success. [Volunteer or leave feedback on issue #1](https://github.com/milkem223/ashborn-research-labs/issues/1). No raw data or endorsement requested.

![Five authentic CPU workloads: original versus metadata-only discovery, with median seconds, 9.52–35.89% lower elapsed time and 96/96 exact decoded-array checks](assets/tiff-benchmark.png)

[Original benchmark data](https://github.com/milkem223/v-swarm-tiff-fast-discovery/blob/69837f8f4433b66d8c8edb23686eaacae5dac1ed/benchmark_results.json) · [Chart generator](tools/make_tiff_demo.py). This visualization depicts previously published measurements, not a new run.

## Published research

| Project | Demonstrated result | Reproduce |
|---|---|---|
| [Faster TIFF discovery](https://github.com/milkem223/v-swarm-tiff-fast-discovery) | Five authentic paired-TIFF conversion workloads showed 9.52–35.89% less median elapsed time with the optional metadata-only discovery path. All 24 native CPU CLI runs passed decoded-array checks (96 CT/label/level checks); six targeted native regressions passed. | [Benchmark, patch, tests and limitations](https://github.com/milkem223/v-swarm-tiff-fast-discovery#tested-results) |
| [Zarr local integrity and bounded repair](https://github.com/milkem223/v-swarm-zarr-local-integrity) | Verified-resume candidate refused deliberate local damage and repaired affected chunks with exact decoded-value checks in bounded native CPU workloads. In one known-damaged TIFF crop, verified single repair was 3.49× as fast as forced full recopy. | [Evidence and reproduction archive](https://github.com/milkem223/v-swarm-zarr-local-integrity#evidence-correctness-and-cost) |

The results are workload-specific. TIFF timings are small CPU benchmarks, not a full-dataset scaling study. Zarr verification adds overhead, including on intact resumes; repair is not universally faster than recopy. Both are proposed software contributions with public evidence, **not** claims of upstream acceptance, external-user adoption, ink detection or prize awards.

## Work in progress

Writer shutdown reliability and surface-rendering improvements are under evaluation. We are not presenting them as native-validated or upstream-ready here; detailed evidence will be linked only when verified and cleared for public release.

## Research standards

- Reproducible tests, frozen baselines and exact output comparisons.
- Separate adapter tests, native integration results and independent external reproduction.
- AI-assisted independent review and human approval before official submissions.
- Credit upstream authors and respect code licenses and data restrictions.
- Prioritize practical improvements feasible on modest hardware.

## Collaboration

If you work with villa TIFF packing or sparse Zarr preparation, we would welcome an independent reproduction, compatibility report or constructive critique. Please use the relevant project repository for technical feedback; the linked READMEs include reproduction steps and limitations.

Follow our progress here or see the [recognition and adoption tracker](RECOGNITION.md).

GitHub: [milkem223](https://github.com/milkem223)
