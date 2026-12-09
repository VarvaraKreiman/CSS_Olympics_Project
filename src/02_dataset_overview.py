import pandas as pd
import os

def analyze_dataset(file_path, label):
    if not os.path.exists(file_path):
        print(f"\nFile '{file_path}' not found.")
        return None, 0.0, 0

    print(f"\n**** {label.upper()} ****")
    core_cols = ['id', 'subreddit', 'author', 'created_utc', 'title', 'selftext', 'body', 'score', 'num_comments']
    df = pd.read_csv(file_path, usecols=lambda c: c in core_cols)
    size_mb = os.path.getsize(file_path) / (1024 * 1024)
    row_count = len(df)

    print(f"a) Size of the file ({label}): {size_mb:.2f} MB")
    print(f"b) Number of rows ({label}): {row_count:,}")

    if 'subreddit' in df.columns:
        print(f"\nd) Breakdown ({label}) by subreddits:")
        print(df['subreddit'].value_counts())

    print(f"\n*** Data example **")
    print(df.head())
    return df, size_mb, row_count

print("**** ANALYSIS OF FINAL DATASETS ****")
posts_df, size_posts, rows_posts = analyze_dataset('data/final_submissions.csv', 'Submissions')
print("\n" + "*" * 60)
comments_df, size_comments, rows_comments = analyze_dataset('data/final_comments.csv', 'Comments')

total_size_mb = size_posts + size_comments
total_rows = rows_posts + rows_comments

if total_rows > 0:
    print("\n" + "=" * 60)
    print("**** DATASET OVERVIEW ***")
    print(f"Total size of the entire dataset: {total_size_mb:.2f} MB ({total_size_mb / 1024:.2f} GB)")
    print(f"Total number of records: {total_rows:,}")
    print("Breakdown by types:")
    print(f"   - Submissions:   {rows_posts:,} ({rows_posts / total_rows * 100:.2f}%) | {size_posts:.2f} MB")
    print(f"   - Comments:  {rows_comments:,} ({rows_comments / total_rows * 100:.2f}%) | {size_comments:.2f} MB")