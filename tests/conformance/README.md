# Conformance Test Coverage

This directory contains tests that validate `pywhatwgurl` against the [Web Platform Tests (WPT)](https://github.com/web-platform-tests/wpt) URL test suite.

## Test Data Coverage

Results on CPython 3.10.19 with `idna 3.20` and [WPT `2fa965b`](https://github.com/web-platform-tests/wpt/tree/2fa965b55c94cbb2f15324aa8a149500fd5f05f9/url).

| JSON File | WPT Vectors | Test File | pytest results |
|-----------|------------:|------------------|----------------|
| `urltestdata.json` | 904 | `test_wpt_urltestdata.py` | 904 passed |
| `setters_tests.json` | 284 | `test_wpt_setters.py` | 284 passed |
| `percent-encoding.json` | 7 | `test_wpt_percent_encoding.py` | 1 passed |
| `toascii.json` | 87 | `test_wpt_toascii.py` | 261 passed |
| `IdnaTestV2.json` | 2,676 | `test_wpt_idna.py` | 5,341 passed, 1 skipped, 10 xpassed |
| `IdnaTestV2-removed.json` | 20 | `test_wpt_idna.py` | 40 passed |

URL parsing, setters and percent-encoding cover **1,195 WPT vectors**. One pytest test checks all seven percent-encoding vectors.

## IDNA Tests

Five IDNA vectors are marked as expected failures in two tests each. All ten passed (`xpassed`). The URL constructor test skips the empty-domain input.

**Total conformance tests: 7,224 (7,213 passed, 1 skipped, 10 xpassed).** See the [traceability matrix](WPT_TRACEABILITY.md) for the breakdown.

## Running Tests

```bash
# Run all conformance tests
uv run pytest tests/conformance/ -v

# Run the 1,571 conformance tests outside the IDNA and ToASCII modules
uv run pytest tests/conformance/ -v --ignore=tests/conformance/test_wpt_idna.py --ignore=tests/conformance/test_wpt_toascii.py
```
