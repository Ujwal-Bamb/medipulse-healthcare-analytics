# Medication Cost Outlier Audit (`medications_clinical.csv`)

**Total Rows:** `51,578` | **Total `total_cost`:** `$165,503,646.73` | **Audit Threshold:** `>$100,000.00` (flagged via `is_cost_outlier = True`; raw values preserved untouched).

## 1. Concentration Summary
- **Records `>$100,000`:** **`77`** (`0.15%` of records)
- **Combined Spend (`>$100,000`):** **`$126,915,873.09`** (**`76.68%`** of all medication spend)
- **Remaining `51,501` Records:** `$38,587,773.64` (`23.32%`)
- **Why `$100,000` is an Audit Threshold (Not an Error Threshold):** Every high-cost row equals exact `base_cost × dispenses` from Synthea (e.g., `Alteplase 100 MG Injection`: `$103,958.40 × 183 dispenses = $19,024,387.20`), driven by unit-price × chronic dispense multipliers in synthetic generation.

## 2. Full `total_cost` Distribution
| Statistic | Value |
| :--- | ---: |
| Minimum | `$0.01` |
| 25th Percentile (P25) | `$1.82` |
| **Median (P50)** | **`$30.67`** |
| **Mean** | **`$3,208.80`** |
| 75th Percentile (P75) | `$129.94` |
| 90th Percentile (P90) | `$389.82` |
| 95th Percentile (P95) | `$1,559.28` |
| 99th Percentile (P99) | `$22,732.57` |
| 99.9th Percentile (P99.9) | `$122,837.95` |
| **Maximum** | **`$19,024,387.20`** |

## 3. Medications Above `$100,000` (`77` Rows Grouped)
| Code | Medication Description | Rows | Total Cost | Max Single Row | Avg Dispenses |
| :--- | :--- | ---: | ---: | ---: | ---: |
| `1804799` | Alteplase 100 MG Injection | 10 | `$110,085,830.40` | `$19,024,387.20` | 110.4 |
| `309362` | Clopidogrel 75 MG Oral Tablet | 21 | `$3,945,068.05` | `$404,295.87` | 233.0 |
| `308971` | carbamazepine 20 MG/ML Oral Suspension [Tegretol] | 2 | `$2,439,480.95` | `$2,077,708.43` | 925.0 |
| `997223` | Donepezil hydrochloride 10 MG Oral Tablet | 3 | `$2,410,660.60` | `$1,471,822.92` | 265.3 |
| `996740` | Memantine hydrochloride 2 MG/ML Oral Solution | 5 | `$1,794,907.64` | `$655,590.32` | 76.8 |
| `313185` | Tacrine 10 MG Oral Capsule | 1 | `$1,637,008.02` | `$1,637,008.02` | 74.0 |
| `997488` | Fexofenadine hydrochloride 30 MG Oral Tablet | 9 | `$1,239,149.68` | `$178,867.00` | 296.2 |
| `705129` | Nitroglycerin 0.4 MG/ACTUAT Mucosal Spray | 6 | `$741,887.80` | `$138,703.30` | 416.0 |
| `1049630` | diphenhydrAMINE Hydrochloride 25 MG Oral Tablet | 5 | `$652,186.95` | `$179,781.00` | 772.2 |
| `312961` | Simvastatin 20 MG Oral Tablet | 5 | `$613,862.97` | `$153,892.44` | 337.4 |
| `1870230` | NDA020800 0.3 ML Epinephrine 1 MG/ML Auto-Injector | 3 | `$328,104.00` | `$117,459.00` | 392.0 |
| `1091392` | Methylphenidate Hydrochloride 20 MG Oral Tablet | 1 | `$306,371.82` | `$306,371.82` | 89.0 |
| `312961` | simvastatin 20 MG Oral Tablet | 1 | `$142,689.28` | `$142,689.28` | 496.0 |
| `106258` | Hydrocortisone 10 MG/ML Topical Cream | 1 | `$137,751.90` | `$137,751.90` | 858.0 |
| `665078` | Loratadine 5 MG Chewable Tablet | 1 | `$122,287.87` | `$122,287.87` | 421.0 |
| `197378` | Astemizole 10 MG Oral Tablet | 1 | `$110,436.90` | `$110,436.90` | 602.0 |
| `1649987` | doxycycline hyclate 100 MG | 1 | `$104,601.70` | `$104,601.70` | 805.0 |
| `849574` | Naproxen sodium 220 MG Oral Tablet | 1 | `$103,586.56` | `$103,586.56` | 616.0 |

Full 77-row export saved to [medication_outliers_gt_100k.csv](file:///c:/Almabetter/Projects/medipulse_healthcare_analytics/docs/clinical_integration_assessment/medication_outliers_gt_100k.csv).
