"""Regression tests for the UTS #46 initial combining mark rule."""

import pytest
from idna import uts46data

from pywhatwgurl import URL, domain_to_ascii
from pywhatwgurl._unicode_marks import UNICODE_VERSION


def test_mark_data_matches_idna_mapping_version() -> None:
    assert UNICODE_VERSION == uts46data.__version__


@pytest.mark.parametrize("be_strict", [False, True])
def test_domain_rejects_initial_unicode18_mark(be_strict: bool) -> None:
    assert domain_to_ascii("\u05c8test.example", be_strict=be_strict) is None


def test_url_rejects_initial_unicode18_mark() -> None:
    with pytest.raises(ValueError):
        URL("https://\u05c8test.example/")


def test_unicode18_mark_after_hebrew_letter_is_valid() -> None:
    domain = "\u05d0\u05c8.example"
    assert domain_to_ascii(domain) == "xn--wdbp.example"
    assert URL(f"https://{domain}/").hostname == "xn--wdbp.example"


@pytest.mark.parametrize(
    "domain",
    [
        "ok.\u05c8test.example",
        "\u00ad\u05c8test.example",  # Mapping removes the soft hyphen.
        "\U0001e4ectest.example",  # Nag Mundari nonspacing mark.
        "\u093etest.example",  # Devanagari spacing mark.
        "\u20ddtest.example",  # Enclosing circle.
        "xn--test-fsf.\u00e9",  # ToASCII decodes the first label.
    ],
)
def test_domain_rejects_mapped_label_with_initial_mark(domain: str) -> None:
    assert domain_to_ascii(domain) is None


def test_ignored_initial_mark_is_removed_before_validation() -> None:
    assert domain_to_ascii("\u034ftest.example") == "test.example"


def test_ascii_domain_with_encoded_initial_mark() -> None:
    domain = "xn--test-fsf.example"
    assert domain_to_ascii(domain) == domain
    assert domain_to_ascii(domain, be_strict=True) is None
