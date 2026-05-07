# Phase 29 ARC Run — Environment Versions

Recorded 2026-04-24 from ARC `routea_crc_h100` conda env, post-completion of SLURM job 41665236.

## Library versions (ARC compute env)

```
torch  2.11.0+cu128
timm   1.0.26
numpy  2.4.3
```

## ARC environment

- Conda env: `/home/anon/software/miniforge3/envs/routea_crc_h100`
- User: `anon`
- Login host: `arc.ucalgary.ca` (job ran on `mgh5`, partition `crc`, 3× H100 80GB)
- HF cache: `/local_scratch/crc/anon/.cache/huggingface`
- LD_LIBRARY_PATH: `$CONDA_PREFIX/lib:...` (required for libstdc++ GLIBCXX_3.4.29)

## Git state at run time

- Branch: `phase24-route-a-refresh`
- Repo head when run started: `c37663c` (Phase 29: mark legacy DELTA_PB = 0.025 as Phase-27-only)
- JSON committed to git in: `abe2c7c` (Phase 29: Route-A audit closure artifact)

## SLURM job

- Job ID: 41665236
- Submitted: 2026-04-22T10:54
- Started: 2026-04-23T06:48:51 (mgh5)
- Completed: 2026-04-24 ~21:00 (38.24h walltime)

## Result summary (from final JSON)

- `certification_maurer_pontil_authoritative.certified_pair_count` = **9** of 10
- `tau_a_lower_bound` = **0.800000**
- 5 B_cert values (live): 0.622340, 0.632459, 0.674769, 0.711186, 0.778375
