# THE OLYMPIC HYPE FUNNEL: HOW MEGA-EVENTS DRIVE MASS DISCUSSION MIGRATION, EMOTIONAL POLARIZATION, AND REAL-WORLD SPORT ADOPTION ON REDDIT

This project contains all code used to analyse Reddit data about Paris 2024 Olympics sports.

## Research Summary

This project investigates how a global mega-event—the 2024 Paris Summer Olympic Games (July 26 – August 11, 2024)—reshapes online sports communities on Reddit. Using 3,270,148 Reddit records (95,331 submissions and 3,174,817 comments; 1,928.78 MB) collected across 8 months (April 1 – November 30, 2024) from r/olympics and 8 dedicated sport subreddits (r/tennis, r/gymnastics, r/swimming, r/archery, r/rowing, r/volleyball, r/badminton, r/fencing), we examine temporal dynamics, cross-community author migration, linguistic shifts, engagement drivers, and real-world sport-adoption intent.

## Key findings

1. Olympics-Driven Surge vs. Independent Ecosystems: Average daily comments in r/olympics surged 61.71x in July–August compared to the April–June baseline (Mann–Whitney U, 𝑝 < 0. 0001, rank-biserial 𝑟 =+ 0. 98), with total ecosystem volume peaking on Closing Day (100,887 records on August 11, 2024). Cross-community synchronization (7-day moving-average Pearson 𝑅) separates tightly synchronized with that surge communities (r/fencing 𝑅 = 0. 96, r/volleyball 𝑅 = 0. 94, r/badminton 𝑅 = 0. 90, r/swimming 𝑅 = 0. 89) from independent ecosystems (r/tennis 𝑅 = 0. 27, driven by Grand Slams; r/archery 𝑅 = 0. 47, driven by autumn bowhunting season).

2. Central Hub & Directional Migration: During the 17-day Games window, r/olympics engaged 101,023 distinct human authors and bridged all 8 sport subreddits. Across posts and comments, 3,250 human authors first active in r/olympics during the Games subsequently migrated to a dedicated sport subreddit, led by r/tennis (1,399), r/gymnastics (673), and r/swimming (625).

3. Creator Concentration & Broad Cohort Decay: Even after excluding AutoModerator and [deleted] accounts, activity across 134,673 human authors during the Games remained heavily concentrated (Gini = 0.789; top 1% produced 38.7% and top 10% produced 74.9% of all content). Broad Games-period newcomer cohorts decayed rapidly to ~12–13% in the first post-Games week and ~1–2% by late September.

4. Newcomer Sport-Adoption Funnel (Right-Censoring Adjusted): Newcomer inflow across the 8 sport subreddits accelerated 1.41x (95% CI: [1.31x, 1.53x], 𝑝 < 0. 0001) in July–August vs. April–June. Out of 3,899 unique newcomers expressing interest or starting a sport, 739 (19.0%) reported taking concrete action; among 639 action-takers with at least 30 follow-up days (April–October), 251 (39.3%) remained active for 30+ days without quitting.

5. Linguistic Shift & Simpson's Paradox in Engagement: During the Games, messages became significantly shorter (r/olympics comments: −9.50 words, Cohen's 𝑑 =− 0. 311, 𝑝 < 0. 0001) and more exclamatory across all communities, while question density remained unchanged in sport subreddits and increased in r/olympics. Visual formats (Image: 19.76 avg. comments; Video / GIF: 16.23) outperformed Text posts (10.78; Kruskal–Wallis 𝐻 = 1451. 03, 𝑝 < 0. 0001). Stratifying post length by media_type resolves a pooled-data Simpson's Paradox where short-titled image/video posts inflate the micro/short length bins.

## Dataset

- Dataset Link: https://drive.google.com/drive/folders/1e1I1RWOROD938Y6Jd_MXHIMxkwrB9wHJ?usp=sharing (`final_submissions.csv` and `final_comments.csv`).
- Primary Raw Source: Pushshift Reddit Dataset on Academic Torrents (monthly `RS_2024-04.zst`–`RS_2024-11.zst` submissions and `RC_2024-04.zst`–`RC_2024-11.zst` comments).
- Extraction Tool: Monthly .zst archives were filtered to the 9 target subreddits and exported to monthly CSVs using SanGreel/reddit-dump-extractor, then merged and deduplicated by id via `src/01_merge_data.py`.

| Dataset File | Records | Share (%) | Size (MB) | Timeframe |
| :--- | ---: | ---: | ---: | --- |
| data/final_submissions.csv | 95,331 | 2.92% | 178.59 | Apr 1 – Nov 30, 2024 |
| data/final_comments.csv | 3,174,817 | 97.08% | 1,750.19 | Apr 1 – Nov 30, 2024 |
| Total | 3,270,148 | 100.00% | 1,928.78 (~1.88 GB) | 8 months, 9 subreddits |
Raw and merged CSV files exceed GitHub's file-size limit and are excluded from version control; download them from the dataset link above and place them in data/.

## Structure

CSS_Olympics_Project/
   data/                                  # Local dataset directory (gitignored)
      final_submissions.csv               # Merged, deduplicated submissions (95,331 rows)
      final_comments.csv                  # Merged, deduplicated comments (3,174,817 rows)
   src/
      01_merge_data.py                    # Chunked streaming merge, empty-column drop, ID deduplication
      02_dataset_overview.py              # Summary metrics, subreddit breakdown, DataFrame preview
      03_evaluate_validation.py           # Manual validation metrics (Q12 precision; Q17 accuracy, F1, confusion matrix)
   notebooks/
      eda-figures.ipynb                   # Unified, self-contained EDA notebook (Q1–Q19, 22 Plotly figures)
      eda.ipynb                           # Unified analysis, self-contained EDA notebook (Q1–Q19, 22 Plotly figures)
   validation/
      validation_sample_q12_labeled.csv   # Manually labeled Q12 sport-mention audit sample (n=180)
      validation_sample_q17_labeled.csv   # Manually labeled Q17 lifecycle audit sample (n=200)
   figures/                               # Exported static figures for reports
      previews
   requirements.txt                       # Python package dependencies
   README.md                              # Project documentation

### File description

| Path | Role |
| :--- | :--|
| src/01_merge_data.py | Streams monthly data/RS_*.csv and data/RC_*.csv files in 100,000-row chunks, removes completely empty columns, normalizes subreddit names, deduplicates globally by id, and atomically writes final_submissions.csv and final_comments.csv. |
| src/02_dataset_overview.py | Computes dataset file sizes (MB/GB), total record counts, submission vs. comment shares, per-subreddit frequencies, and sample DataFrame heads. |
| src/03_evaluate_validation.py | Evaluates manually audited samples in validation/, reporting Q12 sport-mention precision (overall and per sport) and Q17 4-class accuracy, confusion matrix, per-class precision/recall/F1, and Macro-F1. |
| notebooks/eda_figures.ipynb | Extraction of data needed for each visualisation and generation of those visualisations. |
| notebooks/eda.ipynb | Complete exploratory and statistical analysis covering temporal, structural/network, and textual perspectives (Q1–Q19, Figures 1–22). |

## Environment & Dependencies

- Python: 3.10+ (developed and verified on Python 3.14 in WSL Ubuntu)
- Recommended RAM: 4–8 GB (loading final_comments.csv with 3.17M rows uses selective column loading usecols, categorical dtypes, and explicit gc.collect() to remain within ~4.8 GB RAM limits)
- Core Python Packages (requirements.txt):
- numpy
- pandas
- plotly
- scipy
- scikit-learn
- jupyter / ipykernel
- kaleido and nbconvert (optional, for static PNG / PDF export of Plotly figures)


### Setup

```
git clone https://github.com/VarvaraKreiman/CSS_Olympics_Project.git
cd CSS_Olympics_Project

python3 -m venv .venv
source .venv/bin/activate # On Windows PowerShell:
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

# How to run

All commands below assume your working directory is the repository root
(CSS_Olympics_Project/).

### 1. Prepare the Dataset
- Option A (Fastest — use prepared CSVs): Download final_submissions.csv and final_comments.csv from the dataset link and place both files in data/.
- Option B (Rebuild from monthly extracted CSVs): Place monthly RS_*.csv and RC_*.csv files exported by reddit-dump-extractor inside data/, then run:
```
python3 src/01_merge_data.py
```

### 2. Inspect Dataset Overview Metrics
```
python3 src/02_dataset_overview.py
```

### 3. Run the Unified EDA Notebook
Launch Jupyter from the repository root and execute all cells sequentially (Kernel → Restart & Run All):
```
jupyter notebook notebooks/eda.ipynb
```
notebooks/eda.ipynb automatically locates data/final_submissions.csv and data/final_comments.csv (checking data/ and ../data/), generates all 22 visualizations and statistical summary tables, and exports stratified audit samples (validation_sample_q12.csv, validation_sample_q17.csv).

### 4. Verify Manual Regex Validation Metrics
Once the labeled validation CSVs (validation_sample_q12_labeled.csv and
validation_sample_q17_labeled.csv) are in validation/, run:
```
python3 src/03_evaluate_validation.py
```


# Methodology & Validation Highlights
- Timezones & Analysis Windows: Event-level, daily, cohort, retention, linguistic, weekday/weekend, and intraday analyses (Q2, Q4–Q11, Q14, Q18–Q19) use Europe/Paris local time (Games window: 2024-07-26 to 2024-08-11, exclusive upper bound 2024-08-12 00:00). Monthly overviews (Q1) and full-corpus text-mining aggregations (Q12–Q13, Q15, Q17) use UTC dates aligned with Pushshift monthly boundaries.
- Bot & Deleted-Author Filtering: All author-level behavioral and textual analyses (Q6–Q10, Q14–Q15, Q17) consistently exclude [deleted], empty usernames, and AutoModerator.
- Manual Validation Results (src/03_evaluate_validation.py):
- Q12 (Sport Mention Regexes, 𝑛 = 180): Overall Precision = 98.89% (178/180).
- Q17 (4-Class Newcomer Lifecycle Regexes, 𝑛 = 200): Overall Accuracy = 71.50% (143/200), Macro-F1 = 0.7194.
- Security & Reproducibility: This repository contains no API keys, tokens, passwords, or private credentials. All random sampling steps use fixed random_state=42.

# Key Visual Results
![Figure 5: impact of the Olympics on average daily activity](figures/5_impact_average_daily.png)
Picture1: Figure 5: Average daily comment volume across Baseline (Apr–Jun), Peak (Jul–Aug), and Retention (Sep–Nov) periods.

![Figure 13: activity hype. Syncronysed communities](figures/13_activity_hype.png)
Picture 2: Figure 13: Proprietary sport ecosystem activity vs. r/olympics mention resonance sorted by 7-day MA Pearson correlation (𝑅).

![Figure 18: how media in posts affect engagement](figures/18_post_engagement.png)
Picture 3: Figure 18: Engagement by submission media format and stratification of post length resolving Simpson's Paradox.

![Figure 19: real-world interest and adoption](figures/19_real-world_adoption.png)
Picture 4: Figure 19: Global newcomer sport-adoption funnel and per-sport breakdown (excluding November starters from the 30-day retention denominator).