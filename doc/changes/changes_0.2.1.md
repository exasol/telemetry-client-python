# 0.2.1 - 2026-09-30

## Summary

Fix of threading block at the process exit. Fixes `setup()` logic of reconfiguration (semi-private API).

## Bugfixes

* #10: Threading blocks at python exit
* Setup logic was wrong in one of tests.
