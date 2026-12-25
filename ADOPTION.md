# Try V Swarm — independent reproduction guide

We are looking for **one independent researcher** willing to try our published software candidates and report both good and bad results. No endorsement, stars, prize support, raw data uploads or purchase are requested. These are proposed, opt-in contributions, not upstream-supported releases.

## Choose your evaluation

| If you already work with… | Start with | What we need to learn |
|---|---|---|
| Native villa TIFF packing and scalar, paired TIFF patches | [TIFF fast discovery](#1-tiff-fast-discovery) | Can you reproduce the historical timing and exact-output checks, or evaluate the newer guarded converter separately? |
| Local sparse Zarr ink-data preparation and a stable matching source volume | [Zarr local integrity](#2-zarr-local-integrity) | Can a verified resume identify a deliberately damaged local chunk and bounded repair restore exact data? |
| Neither native environment | Documentation review | What is confusing or missing? No need to build the native library or download CT just to help. |

## 1. TIFF fast discovery

[Exact public evidence revision](https://github.com/milkem223/v-swarm-tiff-fast-discovery/tree/69837f8f4433b66d8c8edb23686eaacae5dac1ed). See its README for attribution, dataset terms, prerequisites, supported scalar TIFFs, source blob, and limitations. Native CPU `vc_reader` and compatible dependencies are required. Do not force a large native build on a memory-limited machine.

**Converter safety — read before running any TIFF commands below.** The pinned `candidate.py` is retained for historical benchmark reproduction only. In controlled native tests, an earlier combined candidate reported success but wrote incorrect values when image dtypes differed or a label type could not be represented by the output type. Source inspection shows that neither the pinned `candidate.py` nor the `upstream.py` baseline checks for these two cases; we have not published tests of them on either script. Both could therefore produce the same incorrect values, so agreement between the two outputs is not proof of correctness. `upstream.py`, and `candidate.py` without `--fast-discovery`, can also report completion after a failed write. How often these cases occur in natural datasets is unknown. Run the historical instructions only on disposable copies with fresh output paths, never on production data, and independently check decoded values against the source TIFFs, and check the mapping, before trusting results.

For new work, read the [Mission 027 safety notes](https://github.com/milkem223/v-swarm-tiff-fast-discovery/blob/main/MISSION_027.md) and use the experimental `combined_safe.py` from its linked validated archive. Follow that archive's own reproduction instructions and verify its checksums. It refuses mixed image dtypes, unsafe label casts, mismatched image/label shapes and existing destinations, and stops if a write fails; use a fresh destination and exclusive access. Sample positions can change when annotations are added or removed. There is no concurrent-writer or crash-durability guarantee. The published fast-discovery timings do not measure this newer version.

### A. Start with the small regression check (historical version)

Use an already working compatible native villa Python environment and a fresh disposable checkout.

```sh
git clone https://github.com/milkem223/v-swarm-tiff-fast-discovery.git tiff-eval
cd tiff-eval
git checkout --detach 69837f8f4433b66d8c8edb23686eaacae5dac1ed
git hash-object upstream.py
# Expected: febff44a4a0cc9725307359e190aa0bdbe3f347a
python test_candidate.py
```

Record Python, native library version/build, platform and all results (including any dependency blockers). Six targeted native tests passed in the published environment. These checks alone are not an authentic benchmark.

### B. Reproduce the published extended test (optional)

Review source data terms and read the exact pinned README, `data_manifest.json`, and harnesses first. Check free disk and RAM; skip if constrained. The data downloader retrieves six public image/label pairs, about 48.5 MB of transfer before overhead. The decoded arrays and outputs require additional storage and memory.

```sh
python download_inputs.py
python benchmark.py
```

Use fresh input and output directories; never run on important output paths. The benchmark performs sixteen complete conversions on six predetermined authentic pairs, with independent decoded-array and mapping checks. Intermediate validated run directories are removed by the harness. The benchmark may rewrite result files in the disposable checkout; retain original evidence separately. No data upload.

### C. Replay the historical comparison on your own disposable matching pairs (optional)

For a new converter evaluation, prefer the Mission 027 experimental version above. The commands here reproduce the historical comparison only. Use two or more disposable scalar TIFF pairs with matching filenames under `images/` and `labels/`; do not rename or modify production inputs. If starting with nnU-Net's differently named inputs, arrange a separate compatible test copy. Use identical input, geometry, levels, workers and compression across baseline and candidate. Keep all output names fresh and distinct. The following example assumes 300³ pairs and aligned cell spacing; adjust for your data. Before running, independently confirm a common image dtype across all inputs, that every label dtype is safely representable by that output dtype, and matching image/label shapes. If unsure, skip the historical comparison. After each run, check the log for sample warnings or errors; an exit status of zero does not prove that every sample was written.

```sh
python upstream.py --source /path/to/test-pairs --output baseline-new --gap 20 --chunk-size 64 --num-levels 2 --num-workers 1
python candidate.py --source /path/to/test-pairs --output candidate-new --gap 20 --chunk-size 64 --num-levels 2 --num-workers 1 --fast-discovery
```

Alternate runs with fresh output directories; record actual wall time and cache conditions. Compare decoded CT and label arrays, pyramid levels, gap voxels and mapping, not just exit status or file sizes. The published verifier is an example for the pinned datasets; adapt its oracle to your data before claiming equality. A failed candidate can leave partial arrays; never reuse incomplete output. No unsupported speed, memory, GPU or training-accuracy claim.

## 2. Zarr local integrity

[Exact public evidence revision](https://github.com/milkem223/v-swarm-zarr-local-integrity/tree/00739dc1e395a4b9982a5a1c225c12c6d1a60792). Download the [reviewed evidence ZIP](https://github.com/milkem223/v-swarm-zarr-local-integrity/blob/00739dc1e395a4b9982a5a1c225c12c6d1a60792/V_Swarm_Mission_045_Public_Evidence_Draft.zip) through GitHub. Expected SHA-256: `2427aa5fd118a101287339257936d7b289723827631cda8e1ae0379f342b257b`. Extract into a new directory, verify the archive's internal `SHA256SUMS.txt`, and read its reproduction guide. The inner files and guide are inside the ZIP; they are not separate files in the GitHub repository.

Start with the check-only gate, then consider the native tests only if you already have the required compatible Python 3.14 CPU environment. The archive's exact upstream checkout and dependency recipe govern reproduction. Work on a disposable local output with an unchanged matching local source, preserve backups, and use exclusive access. Do not deliberately damage production data. Test-only injected damage can be used on disposable copies. Verified resume costs additional time on intact outputs; bounded repair is opt-in and not always faster than full recopy. No hostile-file or crash-durability guarantee. Do not claim an authentic natural corruption incident based on a deliberate negative control.

## 3. Return a useful result

Use the [reproduction report](REPRODUCTION_REPORT.md). File it as an issue in this portfolio or the relevant project repository. Please report **failure, inability to run, or no improvement** just as readily as success. Only include non-sensitive summary information and permitted logs; never post CT data, model weights, credentials or private paths.

We will record independent results with links, including unfavorable findings; AI review is not counted as independent external adoption. No citation, star, promotion, or prize support is expected.
