# Spotify popularity analysis

Can audio features explain a track’s popularity? This collaborative regression study compares tree ensembles, linear regression and nearest neighbors. The first question is how to keep repeated songs out of the validation fold.

| Raw rows | Distinct track IDs | IDs appearing more than once | Genres |
|---:|---:|---:|---:|
| 114,000 | 89,741 | 16,641 | 114 |

The local source table contains **24,259 rows beyond the first occurrence of each ID**. A track can occur under multiple genres. Splitting rows at random can put the same song on both sides of an evaluation.

```mermaid
flowchart LR
 A[Spotify table] --> B[Audit IDs and popularity]
 B --> C[Audio and categorical features]
 C --> D[Regression models]
 D --> E[Validation RMSE]
 D --> F[Feature importance]
```

## Reproduce the table check

Obtain a licensed copy of the Spotify tracks CSV separately. The audit needs only Python 3.10+ and a CSV with track_id, track_genre and integer popularity between 0 and 100.

```sh
python3 audit_data.py /path/to/spotify_dataset.csv
```

This command prints counts without exporting track or artist data. The table above comes from running it on the original local snapshot. Another dataset version may give different counts.

## Explore the research code

| File | Purpose |
|---|---|
| [script_eda.py](script_eda.py) | Exploratory plots, clustering and statistical checks |
| [DataPreps.py](DataPreps.py) | Feature selection, encoding and scaling |
| [ModelBuilder.py](ModelBuilder.py) | Regression, shuffled K-fold evaluation and importance analysis |
| [params.yaml](params.yaml) | Input path, targets and seven model choices |

The historical pipeline uses pandas, scikit-learn, LightGBM, XGBoost, PyTorch and MLflow. Review the [dependency snapshot](requirements.txt) in an isolated Python 3.10 environment. Install a platform-compatible PyTorch build in place of the CUDA 11.8 pin on CPU or macOS. The legacy hpsklearn import is provided by hyperopt-sklearn. Use the original indexed table with audio features in the project root. Example research command after installing the dependencies:

```sh
python Main.py -tr decision_tree -target popularity -spt 5
```

## Evaluation limits

Only the data audit and Python syntax were checked for this release. The historical experiment uses row-based K-fold splits. A replication should group by track ID, fit transformations inside each training fold, and compare validation RMSE against a mean baseline. Feature importance describes associations. The hyperparameter search branch is unfinished. No current model score is claimed.

**Co-author** [Muhammad Rizky Yusfian Yusuf](https://github.com/rizkyyusfian) · [Collaborators and source](SOURCE.md) · [License scope](LICENSE.md)
