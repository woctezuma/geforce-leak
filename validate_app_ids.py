import argparse

from src.disk_utils import load_from_disk
from src.fetch_utils import fetch_page


def validate_app_ids(app_ids: list[str], sample_size: int = 25) -> tuple[int, int, int]:
    sample = app_ids[:sample_size]
    items, _ = fetch_page(use_original_endpoint=False, app_ids=sample)
    return len(items), len(sample), len(app_ids)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Estimate how many known appIDs are still returned by the backup endpoint."
    )
    parser.add_argument("--sample-size", type=int, default=25)
    args = parser.parse_args()

    all_app_ids = load_from_disk("data/app_ids.json", verbose=True)

    found, sampled, total = validate_app_ids(all_app_ids, sample_size=args.sample_size)

    print(
        f"Backup endpoint returned {found}/{sampled} sampled appIDs "
        f"({found / sampled:.0%} hit rate) out of {total} known IDs."
    )

    return


if __name__ == "__main__":
    main()
