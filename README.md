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
| [Correct partial-annotation packing and safer snapshot publication](https://github.com/milkem223/v-swarm-tiff-fast-discovery/blob/main/MISSION_027.md) | In 24 authentic-data native CLI invocations with controlled omissions and complete-pair controls, all six corrected partial runs retained exact CT/annotation data. Follow-up experimental `combined_safe.py` passed 34 native packing scenarios, 10 input-robustness cases and four real Dataset059 pair conversions; rejects mixed image dtypes, unsafe label casts and existing destinations. | [Partial-packing evidence](https://github.com/milkem223/v-swarm-tiff-fast-discovery/blob/main/DECEMBER_FOLLOWUP.md) · [Mission 027 validation and safety limitations](https://github.com/milkem223/v-swarm-tiff-fast-discovery/blob/main/MISSION_027.md) |
| [Bounded multichannel surface geometry reuse](https://github.com/milkem223/v-swarm-tiff-fast-discovery/blob/1d008e199080f9167eee39dc9ae084725dcaa589/GEOMETRY_REUSE.md) | Four fixed 128×128 CPU rendering cases on two real-scroll regions, eight CT-derived channels: 21.45–38.14% lower median render elapsed time versus campbelltron1's PR #2971 draft (both built with -O1), with exact values and masks; no demonstrated memory saving. The multichannel rendering and the idea of sharing geometry are campbelltron1's; this is a separate follow-up implementation. | [Pinned CPU evidence and reproduction limits](https://github.com/milkem223/v-swarm-tiff-fast-discovery/blob/1d008e199080f9167eee39dc9ae084725dcaa589/GEOMETRY_REUSE.md) · [Collaboration discussion](https://github.com/ScrollPrize/villa/pull/2971#issuecomment-7955875259) |

**Converter safety:** The published TIFF timings describe the earlier discovery candidate, not `combined_safe.py`. For new work, use the experimental `combined_safe.py` and read the [Mission 027 safety notice](https://github.com/milkem223/v-swarm-tiff-fast-discovery/blob/main/MISSION_027.md) first. In controlled tests, the earlier combined candidate reported success but wrote incorrect values when image data types differed or the label type did not fit the output type. From source reading, the original `candidate.py` has no check for either case. The [evaluator guide](ADOPTION.md) still pins that original version to reproduce its published timings, so run it only on disposable copies. A separate small two-pair warm-cache timing replay of the earlier discovery path measured 28.43% lower median elapsed time with 80/80 exact retained-array checks. Controlled omissions and incompatible dtypes are not evidence of their prevalence in natural datasets; the safer snapshot does not guarantee concurrency or crash durability.

The results are workload-specific. TIFF timings are small CPU benchmarks, not a full-dataset scaling study. Zarr verification adds overhead, including on intact resumes; repair is not universally faster than recopy. These are proposed software contributions with public evidence, **not** claims of upstream acceptance, external-user adoption, ink detection or prize awards.

## Work in progress

Writer shutdown reliability and further surface-rendering improvements remain under evaluation. We are not presenting them as native-validated or upstream-ready here; detailed evidence will be linked only when verified and cleared for public release. The bounded CPU surface-rendering results above are not full-pipeline or GPU speed measurements. Synchronized GPU timing at 1024×1024 has been requested by the PR author and is not done; upstream adoption is not claimed. See the [collaboration tracker](RECOGNITION.md#collaboration-contributions) for scoped public correctness reports and author responses.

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
