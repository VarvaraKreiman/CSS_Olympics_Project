import pandas as pd
import glob

def merge_reddit_files(file_pattern, output_path, label):
    print(f"**** MERGING {label.upper()} ****")
    files = sorted(glob.glob(file_pattern))
    print(f"Files found for merging: {len(files)}")

    if not files:
        print(f"Files ({file_pattern}) not found.\n")
        return

    df_list = [pd.read_csv(f, low_memory=False) for f in files]
    merged_df = pd.concat(df_list, ignore_index=True)

    # Нормалізація назв сабреддітів до нижнього регістру
    if 'subreddit' in merged_df.columns:
        merged_df['subreddit'] = merged_df['subreddit'].astype(str).str.lower().str.strip()
        
    # Очищення від дублікатів
    if 'id' in merged_df.columns:
        initial_rows = len(merged_df)
        merged_df = merged_df.drop_duplicates(subset=['id'])
        print(f"Deleted duplicates ({label}): {initial_rows - len(merged_df)}")

    merged_df.to_csv(output_path, index=False)
    print(f"File {output_path} saved successfully!\n")

merge_reddit_files('data/RS_*.csv', 'data/final_submissions.csv', 'submissions')
merge_reddit_files('data/RC_*.csv', 'data/final_comments.csv', 'comments')