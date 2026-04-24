from dataclasses import dataclass


@dataclass
class FilterDecision:
    allowed: bool
    reason: str


@dataclass
class PostFilter:
    enable_text_filtering: bool
    min_len: int
    max_len: int
    min_alpha_chars: int
    max_url_ratio: float
    blocked_terms: tuple[str, ...]

    def evaluate(self, text: str | None) -> FilterDecision:
        if text is None:
            return FilterDecision(False, "empty")

        normalized = text.strip()
        if not normalized:
            return FilterDecision(False, "empty")

        length = len(normalized)
        if length < self.min_len:
            return FilterDecision(False, "too_short")
        if length > self.max_len:
            return FilterDecision(False, "too_long")

        if not self.enable_text_filtering:
            return FilterDecision(True, "allowed")

        lowered = normalized.lower()
        for blocked in self.blocked_terms:
            if blocked in lowered:
                return FilterDecision(False, "blocked_term")

        alpha_chars = sum(1 for ch in normalized if ch.isalpha())
        if alpha_chars < self.min_alpha_chars:
            return FilterDecision(False, "low_alpha")

        url_tokens = sum(
            1
            for token in normalized.split()
            if token.startswith("http://") or token.startswith("https://")
        )
        token_count = max(len(normalized.split()), 1)
        if (url_tokens / token_count) > self.max_url_ratio:
            return FilterDecision(False, "url_heavy")

        return FilterDecision(True, "allowed")

    def allow(self, text: str | None) -> bool:
        return self.evaluate(text).allowed
