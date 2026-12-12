from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
CHUNK_SIZE = 250_000


def analyze_dataset(file_path: Path, label: str):
    if not file_path.is_file():
        print(f"\nFile '{file_path}' not found.")
        return None, 0.0, 0

    print(f"\n**** {label.upper()} ****")
    core_cols = [
        "id",
        "subreddit",
        "author",
        "created_utc",
        "title",
        "selftext",
        "body",
        "score",
        "num_comments",
    ]
    size_mb = file_path.stat().st_size / (1024 * 1024)
    row_count = 0
    head_df = None
    sub_counts = pd.Series(dtype="int64")

    for chunk in pd.read_csv(
        file_path,
        usecols=lambda c: c in core_cols,
        chunksize=CHUNK_SIZE,
        low_memory=False,
    ):
        if head_df is None:
            head_df = chunk.head()
        row_count += len(chunk)
        if "subreddit" in chunk.columns:
            sub_counts = (
                sub_counts.add(chunk["subreddit"].value_counts(), fill_value=0)
                .astype("int64")
            )

    print(f"a) Size of the file ({label}): {size_mb:.2f} MB")
    print(f"b) Number of rows ({label}): {row_count:,}")

    if not sub_counts.empty:
        print(f"\nd) Breakdown ({label}) by subreddits:")
        print(sub_counts.sort_values(ascending=False))

    print("\n*** Data example ***")
    print(head_df)
    return head_df, size_mb, row_count


if __name__ == "__main__":
    print("**** ANALYSIS OF FINAL DATASETS ****")
    posts_df, size_posts, rows_posts = analyze_dataset(
        DATA_DIR / "final_submissions.csv", "Submissions"
    )
    print("\n" + "*" * 60)
    comments_df, size_comments, rows_comments = analyze_dataset(
        DATA_DIR / "final_comments.csv", "Comments"
    )

    total_size_mb = size_posts + size_comments
    total_rows = rows_posts + rows_comments

    if total_rows > 0:
        print("\n" + "=" * 60)
        print("**** DATASET OVERVIEW ****")
        print(
            f"Total size of the entire dataset: {total_size_mb:.2f} MB "
            f"({total_size_mb / 1024:.2f} GB)"
        )
        print(f"Total number of records: {total_rows:,}")
        print("Breakdown by types:")
        print(
            f"  - Submissions: {rows_posts:,} "
            f"({rows_posts / total_rows * 100:.2f}%) | {size_posts:.2f} MB"
        )
        print(
            f"  - Comments: {rows_comments:,} "
            f"({rows_comments / total_rows * 100:.2f}%) | {size_comments:.2f} MB"
        )