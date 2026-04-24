import re
from dataclasses import dataclass


DID_RE = re.compile(r"^did:[a-z0-9]+:[a-z0-9._:%-]+$")


@dataclass(frozen=True)
class FilterDecision:
    allowed: bool
    reason: str


@dataclass
class PostFilter:
    enable_text_filtering: bool
    min_len: int
    max_len: int
    enable_author_did_validation: bool
    blocked_author_dids: tuple[str, ...]

    def evaluate(self, *, text: str | None, author_did: str | None) -> FilterDecision:
        normalized_author = (author_did or "").strip().lower()
        if not normalized_author:
            return FilterDecision(False, "author_missing")

        if self.enable_author_did_validation and DID_RE.fullmatch(normalized_author) is None:
            return FilterDecision(False, "invalid_author_did")

        if normalized_author in self.blocked_author_dids:
            return FilterDecision(False, "author_blocklisted")

        if text is None:
            return FilterDecision(False, "empty_text")

        length = len(text)
        if length < self.min_len:
            return FilterDecision(False, "too_short")
        if length > self.max_len:
            return FilterDecision(False, "too_long")

        if not self.enable_text_filtering:
            return FilterDecision(True, "allowed")

        # Preserve prior behavior: text filtering remains length-based.
        return FilterDecision(True, "allowed")

    def allow(self, text: str | None) -> bool:
        decision = self.evaluate(text=text, author_did="did:plc:placeholder")
        return decision.allowed
