from pathlib import Path
import glob
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
CHUNK_SIZE = 100_000


def merge_reddit_files(file_pattern: str, output_path: Path, label: str) -> None:
    print(f"**** MERGING {label.upper()} ****")
    files = sorted(glob.glob(file_pattern))
    print(f"Files found for merging: {len(files)}")

    if not files:
        print(f"Files ({file_pattern}) not found.\n")
        return

    # Find completely empty columns without loading everything into RAM
    all_cols: list[str] = []
    seen_col_names: set[str] = set()
    non_empty_cols: set[str] = set()

    for f in files:
        for chunk in pd.read_csv(f, chunksize=CHUNK_SIZE, low_memory=False):
            for col in chunk.columns:
                if col not in seen_col_names:
                    seen_col_names.add(col)
                    all_cols.append(col)
            cols_to_check = [c for c in chunk.columns if c not in non_empty_cols]
            if cols_to_check:
                has_data = chunk[cols_to_check].notna().any()
                non_empty_cols.update(has_data[has_data].index.tolist())

    keep_cols = [c for c in all_cols if c in non_empty_cols]
    empty_cols = [c for c in all_cols if c not in non_empty_cols]
    keep_set = set(keep_cols)

    # Stream-merge, normalize, deduplicate, and write chunk by chunk
    tmp_path = output_path.with_suffix(".csv.tmp")
    seen_ids: set = set()
    deleted_dups = 0
    total_rows = 0
    first_write = True

    for f in files:
        for chunk in pd.read_csv(
            f,
            chunksize=CHUNK_SIZE,
            low_memory=False,
            usecols=lambda c: c in keep_set,
        ):
            chunk = chunk.reindex(columns=keep_cols)

            if "subreddit" in chunk.columns:
                chunk["subreddit"] = (
                    chunk["subreddit"].astype(str).str.lower().str.strip()
                )

            if "id" in chunk.columns:
                before = len(chunk)
                chunk = chunk.drop_duplicates(subset=["id"])
                mask = ~chunk["id"].isin(seen_ids)
                chunk = chunk.loc[mask]
                deleted_dups += before - len(chunk)
                seen_ids.update(chunk["id"].dropna().tolist())

            if not chunk.empty:
                chunk.to_csv(
                    tmp_path,
                    mode="w" if first_write else "a",
                    header=first_write,
                    index=False,
                )
                first_write = False
                total_rows += len(chunk)

    tmp_path.replace(output_path)

    print(f"Deleted duplicates ({label}): {deleted_dups}")
    if empty_cols:
        print(f"Dropped {len(empty_cols)} completely empty columns ({label}): {empty_cols}")
    else:
        print(f"No completely empty columns found ({label}).")
    print(f"Final shape ({label}): {total_rows:,} rows x {len(keep_cols)} columns")
    print(f"File {output_path} saved successfully!\n")


if __name__ == "__main__":
    merge_reddit_files(
        str(DATA_DIR / "RS_*.csv"),
        DATA_DIR / "final_submissions.csv",
        "submissions",
    )
    merge_reddit_files(
        str(DATA_DIR / "RC_*.csv"),
        DATA_DIR / "final_comments.csv",
        "comments",
    )
