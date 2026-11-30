# WHATWG Compliance

pywhatwgurl aims to be a compliant implementation of the [WHATWG URL Standard](https://url.spec.whatwg.org/).

## What is the WHATWG URL Standard?

The WHATWG (Web Hypertext Application Technology Working Group) URL Standard defines how URLs should be parsed, serialized, and manipulated. It was created to:

- **Unify browser behavior**: All major browsers follow this standard
- **Refine generic RFCs**: Adapts the generic URI syntax from RFC 3986 for web browser requirements
- **Define error handling**: Specifies exactly how invalid URLs should be handled

## Conformance Testing

pywhatwgurl is tested against the official [Web Platform Tests (WPT)](https://github.com/web-platform-tests/wpt) for URL parsing. These are the same tests used by browser vendors to verify their implementations.

### Test Results

Results on CPython 3.10.19 with `idna 3.20` and [WPT `2fa965b`](https://github.com/web-platform-tests/wpt/tree/2fa965b55c94cbb2f15324aa8a149500fd5f05f9/url).

| Category | Tests | Status |
|----------|------:|--------|
| URL parsing | 904 | All passed |
| URL setters | 284 | All passed |
| URL setters stripping | 252 | All passed |
| URLSearchParams | 105 | All passed |
| URL and URLSearchParams integration | 7 | All passed |
| URL static methods | 17 | All passed |
| URL JSON serialization | 1 | Passed |
| Percent encoding | 1 | All 7 UTF-8 vectors passed |
| IDNA | 5,392 | 5,381 passed, 1 skipped, 10 xpassed |
| ToASCII | 261 | All passed |

**Total conformance tests: 7,224 (7,213 passed, 1 skipped, 10 xpassed).**

Including the 48 unit tests, the full suite collected 7,272 tests.

### Running Conformance Tests

```bash
# Clone the repository
git clone https://github.com/pywhatwgurl/pywhatwgurl.git
cd pywhatwgurl

# Install dependencies
uv sync

# Download the pinned WPT fixtures
uv run python util/wpt_url_test_data.py download --dest_dir tests/conformance/data

# Run conformance tests
uv run pytest tests/conformance/
```

## IDNA Processing

Five IDNA vectors are marked as expected failures for both `domain_to_ascii()` and the `URL` constructor. All ten tests passed (`xpassed`). The constructor test skips the empty-domain input.

The WHATWG URL Standard specifies `CheckHyphens=false` and
`VerifyDnsLength=false` for non-strict domain-to-ASCII processing.

UTS #46 prohibits a combining mark at the start of a label. pywhatwgurl checks this using Python's `unicodedata`. With `idna 3.20`, CPython 3.10.19 treats U+1E4EC as unassigned and accepts a label starting with that character. CPython 3.14.7 recognizes the mark and rejects the label. See the [UTS #46 validity criteria](https://www.unicode.org/reports/tr46/#Validity_Criteria).

## Comparison with urllib.parse

| Feature | pywhatwgurl | urllib.parse |
|---------|-------------|--------------|
| Standard | WHATWG URL | RFC 3986 |
| Browser compatible | ✅ Yes | ⚠️ Generic URI parser |
| Backslash handling | Converts to `/` | Preserved |
| Default port handling | Omitted | Preserved |
| Host normalization | Lowercase | Preserved |
| Unicode hosts | IDNA encoded | Preserved |

## Contributing to Compliance

Found a compliance issue? Please:

1. Check if it's already reported in [GitHub Issues](https://github.com/pywhatwgurl/pywhatwgurl/issues)
2. If not, open a new issue with:
   - The input URL
   - Expected behavior (per WHATWG spec)
   - Actual behavior
   - Link to the relevant spec section

### Missing Test Cases

If a URL behavior is not covered by the WPT test suite, consider [contributing to WPT](https://github.com/web-platform-tests/wpt/blob/master/CONTRIBUTING.md) directly. This benefits all implementations.

### Conformance Test Discrepancies

Our conformance tests should mirror the WPT test suite exactly. If you find a discrepancy between our tests and WPT, please open an issue or PR to align them.

## Resources

- [WHATWG URL Standard](https://url.spec.whatwg.org/)
- [Web Platform Tests - URL](https://github.com/web-platform-tests/wpt/tree/master/url)
- [MDN: URL API](https://developer.mozilla.org/en-US/docs/Web/API/URL)
