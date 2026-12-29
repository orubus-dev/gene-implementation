import json
from pathlib import Path

from gene.training.pipeline import DatasetRegistry, TrainingDataPipeline


def test_running_pipeline_twice_preserves_both_partitions(tmp_path):
    source = tmp_path / "source"
    source.mkdir()
    with (source / "records.jsonl").open("w", encoding="utf-8") as handle:
        for number in range(1000):
            print(json.dumps({"text": f"sample {number}"}), file=handle)
        print(json.dumps({"text": "sample 0"}), file=handle)

    registry = DatasetRegistry(str(tmp_path / "datasets.json"))
    registry.register(name="fixture", source="local", path=str(source), license="test")
    pipeline = TrainingDataPipeline(registry, str(tmp_path / "normalized"))
    result = pipeline.run()
    dataset = result["datasets"][0]
    assert dataset["duplicates"] == 1
    assert dataset["train"] + dataset["validation"] == 1000
    assert 0 < dataset["validation"] < 100
    files = [Path(dataset[key]) for key in ("train_path", "validation_path")]
    before = [path.read_bytes() for path in files]
    assert pipeline.run() == result
    assert [path.read_bytes() for path in files] == before
