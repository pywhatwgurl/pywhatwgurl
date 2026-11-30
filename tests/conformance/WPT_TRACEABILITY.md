# WPT URL Test Traceability Matrix

This matrix maps the top-level JavaScript test files in the pinned
[WPT URL directory](https://github.com/web-platform-tests/wpt/tree/2fa965b55c94cbb2f15324aa8a149500fd5f05f9/url) to the Python conformance suite.

## Summary

| Top-level WPT JavaScript test files | Count |
|------------------------------------|------:|
| Files mapped to Python tests below | 24 |
| Browser-only files | 4 |
| Lone-surrogate setter file without a Python test mapping | 1 |
| **Total** | **29** |

The five inline cases in `url-setters-lone-surrogates.any.js` exercise URL
setters with lone surrogates. WPT keeps them outside `setters_tests.json`.

## Applicable Tests

### URL and IDNA Tests

| WPT JS File | Python Test File | Python fixture | pytest tests |
|-------------|------------------|--------------|-------|
| `url-constructor.any.js` | `test_wpt_urltestdata.py` | `urltestdata.json` | 904 |
| `url-origin.any.js` | `test_wpt_urltestdata.py` | `urltestdata.json` | Included in the 904 parsing tests |
| `url-setters.any.js` | `test_wpt_setters.py` | `setters_tests.json` | 284 |
| `url-statics-canparse.any.js` | `test_wpt_url_statics.py` | Inline cases | 8 |
| `url-statics-parse.any.js` | `test_wpt_url_statics.py` | Inline cases | 9 |
| `url-tojson.any.js` | `test_wpt_url_tojson.py` | - | 1 |
| `toascii.window.js` | `test_wpt_toascii.py` | `toascii.json` | 261 |
| `IdnaTestV2.any.js` | `test_wpt_idna.py` | `IdnaTestV2.json` | 5,352 (2,676 × 2) |
| `IdnaTestV2-removed.any.js` | `test_wpt_idna.py` | `IdnaTestV2-removed.json` | 40 (20 × 2) |
| `percent-encoding.window.js` | `test_wpt_percent_encoding.py` | `percent-encoding.json` | 1 (7 vectors) |

### Inline Tests (URLSearchParams)

Pytest collects 105 tests in `test_wpt_urlsearchparams.py`. Some Python
tests exercise multiple operations. The module covers these WPT files:

- `urlencoded-parser.any.js`
- `urlsearchparams-constructor.any.js`
- `urlsearchparams-append.any.js`
- `urlsearchparams-delete.any.js`
- `urlsearchparams-get.any.js`
- `urlsearchparams-getall.any.js`
- `urlsearchparams-has.any.js`
- `urlsearchparams-set.any.js`
- `urlsearchparams-size.any.js`
- `urlsearchparams-sort.any.js`
- `urlsearchparams-foreach.any.js`
- `urlsearchparams-stringifier.any.js`

### Other Inline Tests

| WPT JS File | Python Test File | Tests |
|-------------|------------------|-------|
| `url-searchparams.any.js` | `test_wpt_url_searchparams_integration.py` | 7 |
| `url-setters-stripping.any.js` | `test_wpt_setters_stripping.py` | 252 |

---

## Browser-Only Tests (Intentionally Excluded)

| WPT JS File | Reason for Exclusion |
|-------------|---------------------|
| `url-setters-a-area.window.js` | Tests HTML `<a>` and `<area>` element href behavior (DOM) |
| `historical.any.js` | Tests `location`, `createElement`, `structuredClone` (browser APIs) |
| `idlharness.any.js` | Tests Web IDL interface conformance (browser-specific) |
| `javascript-urls.window.js` | Tests `javascript:` URL execution in iframes (browser security) |

---

## Data Files

| WPT File | pywhatwgurl File | WPT vectors |
|----------|------------------|------------|
| `resources/urltestdata.json` | `data/urltestdata.json` | 904 |
| `resources/setters_tests.json` | `data/setters_tests.json` | 284 |
| `resources/toascii.json` | `data/toascii.json` | 87 |
| `resources/IdnaTestV2.json` | `data/IdnaTestV2.json` | 2,676 |
| `resources/IdnaTestV2-removed.json` | `data/IdnaTestV2-removed.json` | 20 |
| `resources/percent-encoding.json` | `data/percent-encoding.json` | 7 |
| `resources/urltestdata-javascript-only.json` | *(not included)* | 2 (JS-specific) |

---

## Known Differences from WPT JS Tests

### Not Applicable to Python

| Difference | Reason |
|------------|--------|
| `urltestdata-javascript-only.json` not tested | Exercises Web IDL conversion of lone surrogates in the input or base URL |
| `toascii.window.js` `<a>`/`<area>` element tests | HTML DOM elements not available in Python |

### Methodology Differences

| WPT JS Test | Python Test | Difference |
|-------------|-------------|------------|
| `url-statics-canparse.any.js` | `test_wpt_url_statics.py` | JS passes `undefined` value; Python passes `"undefined"` string |
| `percent-encoding.window.js` | `test_wpt_percent_encoding.py` | JS uses iframe navigation; Python calls `percent_encode_after_encoding()` for the UTF-8 vectors |

### JS-Only Tests (Intentionally Excluded by Design)

| WPT JS Test | Feature | Reason |
|-------------|---------|--------|
| `urlsearchparams-constructor.any.js` | `DOMException` as arg | Browser-only API |
| `urlsearchparams-constructor.any.js` | `FormData` as arg | Browser-only API |
| `urlsearchparams-constructor.any.js` | `Symbol.iterator` | JS protocol; Python uses `__iter__` |
| `urlsearchparams-constructor.any.js` | Lone surrogate dict keys | The Python suite omits Web IDL conversion of lone surrogate keys |
| `urlsearchparams-delete.any.js` | `null`/`undefined` key coercion | JS auto-coerces; Python callers pass strings |
| `urlsearchparams-has.any.js` | `null`/`undefined` value coercion | JS auto-coerces; Python callers pass strings |
| `urlsearchparams-append.any.js` | `null` name/value coercion | JS auto-coerces; Python callers pass strings |

### Extra Coverage in Python

| Python Test | Benefit |
|-------------|---------|
| `test_wpt_urltestdata.py` | Tests `origin` field inline (WPT has separate `url-origin.any.js`) |
| `test_wpt_idna.py` | Tests both `domain_to_ascii()` directly AND via URL constructor (2× coverage) |
| `test_wpt_toascii.py` | Tests via `domain_to_ascii()`, `host` setter, AND `hostname` setter (3 paths) |

---

## Test Count Summary

Results on CPython 3.10.19 with `idna 3.20` and [WPT `2fa965b`](https://github.com/web-platform-tests/wpt/tree/2fa965b55c94cbb2f15324aa8a149500fd5f05f9/url).

| Scope | Collected | Passed | Skipped | Xpassed | Xfailed |
|-------|----------:|-------:|--------:|--------:|--------:|
| Conformance | 7,224 | 7,213 | 1 | 10 | 0 |
| Unit | 52 | 52 | 0 | 0 | 0 |
| **Full suite** | **7,276** | **7,265** | **1** | **10** | **0** |
