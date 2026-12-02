```markdown
# Lab Proof: sklearn Model Training + Evaluation

## 1. Goal and files changed
Goal: build a KNN model to predict customer churn (Telco dataset) and evaluate it.
Files: `churn_prediction.py`, `day3lab.ipynb` (Part 1 breast cancer),
`day3labsstep2.ipynb` (Part 2 churn), `WA_Fn-UseC_-Telco-Customer-Churn.csv`.

## 2. One run and its evidence
Input: `python churn_prediction.py`
Evidence:
- ![Churn by contract](churn_by_contract.png)
- ![K comparison](churn_k_comparison.png)
- Dataset: 7043 rows, 21 columns. About 27% of customers churned.
- After cleaning: 7032 rows, 30 features. Split: 5625 train / 1407 test.

## 3. Final output
Best K: not provided in the run details.
Accuracy: not provided, Precision: not provided, Recall: not provided.
Always predicting "no churn" would score about 73%, so accuracy alone is misleading.
Finding: month-to-month customers churn ~43%, vs ~11% (one year) and ~3% (two year).
Recommendation: offer longer-contract incentives to new month-to-month customers.

## 4. Failure or limitation
`TotalCharges` loaded as text because 11 rows contained blank spaces. pandas showed
no missing values, so I only found it by checking `df.dtypes`. I converted it with
`pd.to_numeric(errors="coerce")` and dropped those 11 rows.
Also: I chose K using the test set, so the result is slightly optimistic.

## 5. Reusable rule
Check column data types before training, because blank text can hide as "no missing values".
```
