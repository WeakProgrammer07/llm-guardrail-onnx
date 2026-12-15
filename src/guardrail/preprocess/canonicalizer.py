"""NFKC normalization, invisible-character stripping, homoglyph folding, and payload decoding."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class CanonicalResult:
    original_text: str
    canonical_text: str
    decoded_payloads: list[str] = field(default_factory=list)
    obfuscation_flags: list[str] = field(default_factory=list)
