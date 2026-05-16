"""
Verify FP rate per (model, attack) on ASVspoof 5 eval.
FP = spoof utterance (label==0) with score >= 0.5 (bonafide-like)
FP rate = FP count / total spoof utterances of that attack
"""
import pickle
import pandas as pd
import numpy as np

print("Loading error_analysis.pkl...")
with open('results/error_analysis/asvspoof5/error_analysis.pkl', 'rb') as f:
    data = pickle.load(f)

df = data['df']
print(f"DataFrame shape: {df.shape}")
print(f"Label distribution: {df['label'].value_counts().to_dict()}")
print(f"Unique attacks: {sorted(df['attack'].dropna().unique())}")
print()

MODELS = ['AASIST', 'AASIST-L', 'LFCC+LCNN', 'XLS-R+AASIST', 'XLS-R+Nes2Net']

# Check for NaN in attack column
nan_count = df['attack'].isna().sum()
print(f"NaN in 'attack' column: {nan_count}")

# Spoof rows only (label == 0)
spoof_df = df[df['label'] == 0].copy()
print(f"Total spoof rows: {len(spoof_df)}")
print()

results = {}

for model in MODELS:
    score_col = f"{model}_score"
    if score_col not in df.columns:
        print(f"WARNING: {score_col} not found, skipping")
        continue

    # FP: spoof with score >= 0.5
    spoof_m = spoof_df[['attack', score_col]].copy()
    spoof_m['is_fp'] = spoof_m[score_col] >= 0.5

    grouped = spoof_m.groupby('attack').agg(
        total=('is_fp', 'count'),
        fp_count=('is_fp', 'sum')
    )
    grouped['fp_rate'] = grouped['fp_count'] / grouped['total']
    grouped = grouped.sort_values('fp_rate', ascending=False)

    results[model] = grouped
    top5 = grouped.head(5)
    print(f"=== {model} === Top-5 attacks by FP rate ===")
    print(f"{'Attack':<10} {'Total spoof':>12} {'FP count':>10} {'FP rate':>10}")
    print("-" * 48)
    for atk, row in top5.iterrows():
        print(f"{str(atk):<10} {int(row['total']):>12} {int(row['fp_count']):>10} {row['fp_rate']:>10.4f}")
    print()

# Verify claims
print("=" * 60)
print("CLAIM VERIFICATION")
print("=" * 60)

# Claim 2: A28 is top for XLS-R+AASIST and XLS-R+Nes2Net
print("\nClaim 2: A28 is #1 FP attack for both XLS-R models")
for model in ['XLS-R+AASIST', 'XLS-R+Nes2Net']:
    if model not in results:
        print(f"  {model}: NO DATA")
        continue
    top1 = results[model].index[0]
    top1_rate = results[model].iloc[0]['fp_rate']
    top1_total = results[model].iloc[0]['total']
    a28_rank = list(results[model].index).index('A28') + 1 if 'A28' in results[model].index else 'N/A'
    a28_rate = results[model].loc['A28', 'fp_rate'] if 'A28' in results[model].index else None
    a28_total = results[model].loc['A28', 'total'] if 'A28' in results[model].index else None
    claim_true = top1 == 'A28'
    print(f"  {model}: #1 = {top1} (rate={top1_rate:.4f}, n={int(top1_total)})")
    if a28_rate is not None:
        print(f"    A28 rank={a28_rank}, rate={a28_rate:.4f}, n={int(a28_total)}")
    print(f"    A28 is #1: {claim_true}")

# Claim 3: A26 is top for AASIST and AASIST-L
print("\nClaim 3: A26 is #1 FP attack for AASIST and AASIST-L")
for model in ['AASIST', 'AASIST-L']:
    if model not in results:
        print(f"  {model}: NO DATA")
        continue
    top1 = results[model].index[0]
    top1_rate = results[model].iloc[0]['fp_rate']
    top1_total = results[model].iloc[0]['total']
    a26_rank = list(results[model].index).index('A26') + 1 if 'A26' in results[model].index else 'N/A'
    a26_rate = results[model].loc['A26', 'fp_rate'] if 'A26' in results[model].index else None
    a26_total = results[model].loc['A26', 'total'] if 'A26' in results[model].index else None
    claim_true = top1 == 'A26'
    print(f"  {model}: #1 = {top1} (rate={top1_rate:.4f}, n={int(top1_total)})")
    if a26_rate is not None:
        print(f"    A26 rank={a26_rank}, rate={a26_rate:.4f}, n={int(a26_total)}")
    print(f"    A26 is #1: {claim_true}")

# Check LFCC+LCNN top attack too
print("\nLFCC+LCNN top attack:")
if 'LFCC+LCNN' in results:
    top1 = results['LFCC+LCNN'].index[0]
    top1_rate = results['LFCC+LCNN'].iloc[0]['fp_rate']
    top1_total = results['LFCC+LCNN'].iloc[0]['total']
    print(f"  #1 = {top1} (rate={top1_rate:.4f}, n={int(top1_total)})")
