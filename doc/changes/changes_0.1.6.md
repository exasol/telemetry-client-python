# 0.1.6 - 2026-12-16

## Summary

This release switches to [Trusted Publishing](https://docs.pypi.org/trusted-publishers/).

## Security Issues

This release fixes vulnerabilities by updating dependencies:

| Dependency | Vulnerability | Affected | Fixed in |
|------------|---------------|----------|----------|
| black | CVE-2026-114134 | 26.5.1 | 26.10.1 |
| certifi | PYSEC-2026-4320 | 2026.7.22 | 2026.10.18 |
| filelock | CVE-2026-112907 | 3.32.3 | 4.2.1 |
| filelock | CVE-2026-112908 | 3.32.3 | 4.2.1 |
| filelock | CVE-2026-112909 | 3.32.3 | 4.2.1 |
| filelock | CVE-2026-112910 | 3.32.3 | 4.2.1 |
| filelock | CVE-2026-112911 | 3.32.3 | 4.2.1 |
| filelock | CVE-2026-112913 | 3.32.3 | 4.2.1 |
| filelock | CVE-2026-112915 | 3.32.3 | 4.2.1 |
| filelock | CVE-2026-112935 | 3.32.3 | 4.2.1 |
| filelock | CVE-2026-112936 | 3.32.3 | 4.0.9 |
| filelock | CVE-2026-112938 | 3.32.3 | 4.2.1 |
| filelock | CVE-2026-112939 | 3.32.3 | 4.2.1 |
| filelock | CVE-2026-112940 | 3.32.3 | 4.2.1 |
| filelock | CVE-2026-144333 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144334 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144335 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144336 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144338 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144339 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144340 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144342 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144352 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144353 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144381 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144382 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144383 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144384 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144385 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144386 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144387 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144388 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144389 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144391 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144392 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144393 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144394 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144395 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144403 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144404 | 3.32.3 | 4.3.0 |
| filelock | CVE-2026-144405 | 3.32.3 | 4.2.12 |
| msgpack | CVE-2026-114613 | 1.2.1 | 1.2.3 |
| pylint | CVE-2026-114608 | 4.0.7 | 4.0.9 |
| soupsieve | CVE-2026-126190 | 2.9.2 | 4.0.0 |
| soupsieve | CVE-2026-126191 | 2.9.2 | 3.0.2 |
| soupsieve | CVE-2026-126192 | 2.9.2 | 2.10.0 |
| soupsieve | CVE-2026-126193 | 2.9.2 | 3.0.2 |
| urllib3 | PYSEC-2026-4175 | 2.7.0 | 2.8.0 |
| urllib3 | PYSEC-2026-4176 | 2.7.0 | 2.8.0 |
| urllib3 | PYSEC-2026-4177 | 2.7.0 | 2.8.0 |
| virtualenv | CVE-2026-113714 | 21.7.4 | 21.14.9 |
| virtualenv | CVE-2026-113717 | 21.7.4 | 21.14.9 |
| virtualenv | PYSEC-2026-4011 | 21.7.4 | 21.7.12 |
| virtualenv | PYSEC-2026-4012 | 21.7.4 | 21.7.11 |
| virtualenv | PYSEC-2026-4013 | 21.7.4 | 21.7.13 |
| virtualenv | PYSEC-2026-4014 | 21.7.4 | 21.7.12 |
| virtualenv | PYSEC-2026-4372 | 21.7.4 | 21.14.10 |
| virtualenv | PYSEC-2026-4374 | 21.7.4 | 21.14.9 |
| virtualenv | PYSEC-2026-4375 | 21.7.4 | 21.14.9 |
| virtualenv | PYSEC-2026-4377 | 21.7.4 | 21.14.9 |
| virtualenv | PYSEC-2026-4378 | 21.7.4 | 21.14.9 |
| virtualenv | PYSEC-2026-4379 | 21.7.4 | 21.14.9 |
| virtualenv | PYSEC-2026-4380 | 21.7.4 | 21.14.9 |
| virtualenv | PYSEC-2026-4381 | 21.7.4 | 21.14.9 |
| virtualenv | PYSEC-2026-4382 | 21.7.4 | 21.14.9 |
| virtualenv | PYSEC-2026-4384 | 21.7.4 | 21.14.7 |
| virtualenv | PYSEC-2026-4385 | 21.7.4 | 21.14.4 |
| virtualenv | PYSEC-2026-4386 | 21.7.4 | 21.14.2 |
| virtualenv | PYSEC-2026-4387 | 21.7.4 | 21.14.2 |

## Bugfixes

* #10: Threading blocks at python exit
* Setup logic was wrong in one of tests.

## Refactorings

* #10: Threading blocks at python exit
* Setup logic was wrong in one of tests.
* Removed support for Python < 3.11.5 and update exasol-toolbox to 14.0.1
* #28: Switched to Trusted Publishing

## Dependency Updates

### `main`

* Updated dependency `urllib3:2.7.0` to `2.8.1`

### `dev`

* Updated dependency `exasol-toolbox:10.4.0` to `14.0.1`
* Removed dependency `poetry:2.4.1`
* Updated dependency `types-requests:2.33.0.20260712` to `2.33.0.20261030`
