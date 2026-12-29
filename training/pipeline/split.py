from __future__ import annotations

import hashlib


class DatasetSplitter:

    def __init__(
        self,
        validation_ratio: float = 0.02,
        seed: int = 42,
    ) -> None:

        if not 0 <= validation_ratio < 1:
            raise ValueError(
                "validation_ratio must be "
                "between 0 and 1."
            )

        self.validation_ratio = (
            validation_ratio
        )

        self.seed = seed

    def assign(
        self,
        record_id: str,
    ) -> str:

        # A character sum clusters every 64-digit record ID near the middle
        # of the range, leaving the default validation set empty.
        key = f"{self.seed}:{record_id}".encode("utf-8")
        value = int.from_bytes(hashlib.sha256(key).digest()[:8], "big")
        bucket = value / (1 << 64)

        return (
            "validation"
            if bucket
            < self.validation_ratio
            else "train"
        )
