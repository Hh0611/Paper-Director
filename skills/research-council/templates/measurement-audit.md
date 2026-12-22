# Measurement & Anomaly Audit

## 1. Construct–indicator map
| construct | indicator / variable | data source | unit / scale | reliability / measurement error | validity threats | evidence grade |
|---|---|---|---|---|---|---|
| | | | | | | |

## 2. Missingness, imputation and preprocessing
- Missingness pattern and mechanism:
- Imputation method and timing:
- Normalization / transformation / fitting scope:
- Sensitivity to preprocessing choices:

## 3. Statistical evidence strength
- Sample size / effective N:
- Effect size and confidence interval:
- Power / minimum detectable effect:
- Multiplicity / multiple testing handling:
- Seeds / randomisation:
- Independent replication or source:

## 4. Anomaly ledger
| anomaly_id | detection method | raw observation | cleaning / transformation | influence / sensitivity result | alternative explanation | decision (retain/winsorize/remove/unknown) |
|---|---|---|---|---|---|---|
| | | | | | | |

## 5. Source independence and provenance
- Primary vs secondary vs proxy vs synthetic:
- Data / code / commit / environment hashes:
- Conflicting sources or retractions:
- Wording ceiling for current evidence:

## 6. Verdict
**PASS | HOLD | FAIL**

- red_flags:
- required_checks:
- escalation: