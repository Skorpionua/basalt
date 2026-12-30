# Measurements for the pull request "a park and a restore share the checkpoints' running states"

Baseline: `0ef033aee`. Candidate: the same revision with the `src/` and `include/` part of the pull request.
Server: `basalt serve --config config.json`. The client scripts take an output directory as the first argument and call port 18990 on this host, which was mapped to the server's port 8080.

| Files | Content |
| --- | --- |
| `four-main-1`, `four-pr-2`, `four-pr-3`, `four-main-4` | `TALKS=4 TURNS=6 load.py OUT`, in run order: cache and prompt lines of the engine log, and the time of each request. |
| `seven-main-1`, `seven-pr-2`, `seven-pr-3`, `seven-main-4` | `TALKS=7 TURNS=14 load.py OUT`, in run order. |
| `recall-main`, `recall-pr`, `recall-check-build` | `recall.py OUT`: 48 requests. `check-build` is the pull request with `check-build.patch`. |
| `check-build.patch` | Test build only: a checksum of every state when it is first shared, compared at each later park, at each restore of a shared state and when the block is freed. |
| `bytes-rotation.log` | The comparison during `recall.py OUT`. |
| `bytes-hard-cases.log` | The comparison during `hard_cases.py OUT`. |
| `bytes-control-flipped-byte.log` | The same with `VERIFY_FLIP=1`: every park flips one byte of its newest checkpoint. |
| `with5512-*` | Release 0.12.0 with #5512, without and with this change, in run order. `TALKS=4 TURNS=6 load.py OUT`. |
| `oneslot-*` | The same with `max-running` 1 and an earlier build of this change. |
