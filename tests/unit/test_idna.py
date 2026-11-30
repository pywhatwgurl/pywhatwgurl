"""Regression tests for Unicode 18 IDNA mapping through the public API."""

from __future__ import annotations

import pytest

from pywhatwgurl import URL, domain_to_ascii


# These WPT domains contain characters first assigned in Unicode 18.0.
_UNICODE_18_DOMAINS = (
    pytest.param(
        "\u2d0d\U0003f8cd\ua868\u05ae.\u2d1e",
        "xn--5cb172r175fug38a.xn--mlj",
        id="U+3F8CD",
    ),
    pytest.param(
        "\U0003e8ac.\u0729.\ucbd95",
        "xn--t92s.xn--znb.xn--5-y88f",
        id="U+3E8AC",
    ),
)


@pytest.mark.parametrize("domain,ascii_domain", _UNICODE_18_DOMAINS)
def test_domain_to_ascii_accepts_unicode_18(domain: str, ascii_domain: str) -> None:
    """Convert Unicode 18 domain characters to their expected Punycode."""
    assert domain_to_ascii(domain) == ascii_domain


@pytest.mark.parametrize("domain,ascii_domain", _UNICODE_18_DOMAINS)
def test_url_constructor_accepts_unicode_18(domain: str, ascii_domain: str) -> None:
    """Parse URLs containing Unicode 18 domain characters."""
    url = URL(f"https://{domain}/x")

    assert url.host == ascii_domain
    assert url.hostname == ascii_domain
    assert url.pathname == "/x"
    assert url.href == f"https://{ascii_domain}/x"
