from .pipeline import (
    TrainingDataPipeline,
    DatasetRegistry,
    DatasetSpec,
    DatasetNormalizer,
    NormalizedRecord,
    Deduplicator,
    DatasetSplitter,
)


def __getattr__(name):
    # Dataset preparation does not require the optional tokenizer backend.
    if name == "TokenizerTrainer":
        from .tokenizer import TokenizerTrainer
        return TokenizerTrainer
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

__all__ = [
    "TrainingDataPipeline",
    "DatasetRegistry",
    "DatasetSpec",
    "DatasetNormalizer",
    "NormalizedRecord",
    "Deduplicator",
    "DatasetSplitter",
    "TokenizerTrainer",
]
