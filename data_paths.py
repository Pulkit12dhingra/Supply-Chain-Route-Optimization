"""Filesystem helpers for generated application datasets."""

from pathlib import Path
from typing import Any


def write_datasets(
    shipments_df: Any,
    estimations_df: Any,
    output_dir: str | Path | None = None,
) -> tuple[Path, Path]:
    """Write generated datasets to the app's data directory.

    The default is anchored to this module, not the caller's working directory.
    An explicit output directory is supported for isolated tests and tooling.
    """
    target_dir = (
        Path(output_dir)
        if output_dir is not None
        else Path(__file__).resolve().parent / "data"
    )
    target_dir.mkdir(parents=True, exist_ok=True)

    shipments_path = target_dir / "shipments.csv"
    estimations_path = target_dir / "estimations.csv"
    shipments_df.to_csv(shipments_path, index=False)
    estimations_df.to_csv(estimations_path, index=False)
    return shipments_path, estimations_path
