# v3.1 (Claude QA, 2026-12-24)
Only `build_extended.py` changed (see `../qa/v3_1_postlude_fix.diff`): the postlude audio now ends exactly on the last
video frame (243.7667 s) instead of running 13 ms past it. All other files are byte-identical to Production Code v3
(SHA-256 of the v3 zip: 0afe44de9b8ae2cb653a71c3004ebeb6a7258c009f55894148b39d838902f1de).
Tested: test_slates.py 17/17 PASS; real-WAV build: song sample-identical at 12.000 s; audio = video = 243.766667 s.
