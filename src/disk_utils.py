import json
from typing import Any


def save_to_disk(data: list[dict[str, Any]], fname: str, verbose: bool = False) -> None:
    with open(fname, "w", encoding="utf8") as f:
        json.dump(data, f)

    if verbose:
        print(f"#entries = {len(data)}")

    return


def load_from_disk(fname: str, verbose: bool = False) -> list[dict[str, Any]]:
    with open(fname, "r", encoding="utf8") as f:
        data = json.load(f)

    if verbose:
        print(f"#entries = {len(data)}")

    return data
