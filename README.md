# Measurements for the pull request "a park keeps the cells its slot was restored from"

Baseline: `9aa42c609`. Candidate: the same revision with the `src/` and `include/` part of the pull request.
Server: `basalt serve --config config.json`. The client scripts take an output directory as the first argument.

| Files | Content |
| --- | --- |
| `abba-main-1`, `abba-pr-2`, `abba-pr-3`, `abba-main-4` | The four runs of `abba_load.py` in run order: cache and prompt lines of the engine log, and the time of each request. |
| `recall-a-*` | `recall_a.py OUT 20000 21`: 100 requests, 5 texts. |
| `recall-b-*` | `recall_b_c.py OUT 20000 5`: 48 requests. `check-build` is the build with `check-build.patch`. |
| `recall-c-pr` | `recall_b_c.py OUT 20000 11`: 48 requests. |
| `check-build.patch` | Test build only: a second, full K/V copy at every park, compared byte by byte with the first. |
| `bytes-rotation.log` | The comparison during `recall_b_c.py OUT 20000 5`. |
| `bytes-hard-cases.log` | The comparison during `hard_cases.py`. |
| `bytes-control-flipped-byte.log` | The same with `VERIFY_FLIP=1`, which flips one byte before each comparison. |
