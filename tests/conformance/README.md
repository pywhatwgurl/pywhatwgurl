# Conformance Test Coverage

This directory contains tests that validate `pywhatwgurl` against the [Web Platform Tests (WPT)](https://github.com/web-platform-tests/wpt) URL test suite.

## Test Data Coverage

Results on CPython 3.10.19 with `idna 3.20` and [WPT `2fa965b`](https://github.com/web-platform-tests/wpt/tree/2fa965b55c94cbb2f15324aa8a149500fd5f05f9/url).

| JSON file | WPT vectors | Python test file | pytest results |
|-----------|------------:|------------------|----------------|
| `urltestdata.json` | 904 | `test_wpt_urltestdata.py` | 904 passed |
| `setters_tests.json` | 284 | `test_wpt_setters.py` | 284 passed |
| `percent-encoding.json` | 7 | `test_wpt_percent_encoding.py` | 1 passed |
| `toascii.json` | 87 | `test_wpt_toascii.py` | 261 passed |
| `IdnaTestV2.json` | 2,676 | `test_wpt_idna.py` | 5,341 passed, 1 skipped, 10 xpassed |
| `IdnaTestV2-removed.json` | 20 | `test_wpt_idna.py` | 40 passed |

URL parsing, setters and percent-encoding account for **1,195 WPT vectors**.
One pytest test loops over all seven percent-encoding vectors. Each ToASCII
vector runs through three paths and each IDNA vector through two.

## IDNA results

All ten tests marked as expected failures passed with `idna 3.20`. They cover
five vectors through both `domain_to_ascii()` and the URL constructor. The
constructor test skips the empty-domain input.

Including the tests with inline inputs, pytest collected **7,224 conformance
tests** and reported **7,213 passed, 1 skipped, 10 xpassed**. The
[traceability matrix](WPT_TRACEABILITY.md) maps the suites to their WPT files.

## Running Tests

```bash
# Run all conformance tests
uv run pytest tests/conformance/ -v

# Run the 1,571 conformance tests outside the IDNA and ToASCII modules
uv run pytest tests/conformance/ -v --ignore=tests/conformance/test_wpt_idna.py --ignore=tests/conformance/test_wpt_toascii.py
```
