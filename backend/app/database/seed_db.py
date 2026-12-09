from sqlalchemy.orm import Session


PROLOG_SOURCE = r"""
:- discontiguous disease/4.
:- discontiguous disease/5.
:- discontiguous disease_direction/2.
:- discontiguous test_alias/2.

% ==================================================
% UNIFIED MEDICAL KNOWLEDGE BASE (MERGED & CLEANED)
% Adults only - Educational project
%
% Predicates:
%   disease(Name, Test, Low, High).
%   disease(Name, Test, Low, High, Sex).
%   disease_direction(Name, low | high).
%   test_alias(AliasTest, CanonicalTest).
%
% Sex = male or female
% Total Unique Tests: 478
% ==================================================

unit_conversion('fasting_glucose', 'mmol/L', 'mg/dL', 18.0182, 0).

% --------------------------------------------------
% 1. Absolute Basophil Count
% Test ID: absolute_basophil_count | Unit: cells/uL
% --------------------------------------------------
disease(low_absolute_basophil_count, absolute_basophil_count, 0, 200).
disease(high_absolute_basophil_count, absolute_basophil_count, 0, 200).

% --------------------------------------------------
% 2. Absolute Eosinophil Count
% Test ID: absolute_eosinophil_count | Unit: cells/uL
% --------------------------------------------------
disease(low_absolute_eosinophil_count, absolute_eosinophil_count, 0, 500).
disease(high_absolute_eosinophil_count, absolute_eosinophil_count, 0, 500).

% --------------------------------------------------
% 3. Absolute Eosinophil Count
% Test ID: absolute_eosinophils | Unit: 10^9/L
% --------------------------------------------------
disease(high_absolute_eosinophils, absolute_eosinophils, 0, 0.48).

% --------------------------------------------------
% 4. Absolute Lymphocyte Count
% Test ID: absolute_lymphocyte_count | Unit: cells/uL
% --------------------------------------------------
disease(low_absolute_lymphocyte_count, absolute_lymphocyte_count, 1000, 4000).
disease(high_absolute_lymphocyte_count, absolute_lymphocyte_count, 1000, 4000).

% --------------------------------------------------
% 5. Absolute Lymphocyte Count
% Test ID: absolute_lymphocytes | Unit: 10^9/L
% --------------------------------------------------
disease(low_absolute_lymphocytes, absolute_lymphocytes, 0.95, 3.07).
disease(high_absolute_lymphocytes, absolute_lymphocytes, 0.95, 3.07).

% --------------------------------------------------
% 6. Absolute Monocyte Count
% Test ID: absolute_monocyte_count | Unit: cells/uL
% --------------------------------------------------
disease(low_absolute_monocyte_count, absolute_monocyte_count, 200, 800).
disease(high_absolute_monocyte_count, absolute_monocyte_count, 200, 800).

% --------------------------------------------------
% 7. Absolute Monocyte Count
% Test ID: absolute_monocytes | Unit: 10^9/L
% --------------------------------------------------
disease(low_absolute_monocytes, absolute_monocytes, 0.26, 0.81).
disease(high_absolute_monocytes, absolute_monocytes, 0.26, 0.81).

% --------------------------------------------------
% 8. Absolute Neutrophil Count
% Test ID: absolute_neutrophil_count | Unit: cells/uL
% --------------------------------------------------
disease(low_absolute_neutrophil_count, absolute_neutrophil_count, 1500, 8000).
disease(high_absolute_neutrophil_count, absolute_neutrophil_count, 1500, 8000).

% --------------------------------------------------
% 9. Absolute Neutrophil Count
% Test ID: absolute_neutrophils | Unit: 10^9/L
% --------------------------------------------------
disease(low_absolute_neutrophils, absolute_neutrophils, 1.56, 6.45).
disease(high_absolute_neutrophils, absolute_neutrophils, 1.56, 6.45).

% --------------------------------------------------
% 10. Angiotensin-Converting Enzyme (ACE)
% Test ID: ace | Unit: U/L
% Aliases: serum_ace
% --------------------------------------------------
disease(low_ace, ace, 16, 85).
disease(high_ace, ace, 16, 85).

% --------------------------------------------------
% 11. Acetaminophen
% Test ID: acetaminophen | Unit: mcg/mL
% --------------------------------------------------
disease(low_acetaminophen, acetaminophen, 0, 20).
disease(high_acetaminophen, acetaminophen, 0, 20).

% --------------------------------------------------
% 12. Acid Phosphatase Prostatic
% Test ID: acid_phosphatase_prostatic | Unit: units/mL
% --------------------------------------------------
disease(low_acid_phosphatase_prostatic, acid_phosphatase_prostatic, 0.1, 0.4).
disease(high_acid_phosphatase_prostatic, acid_phosphatase_prostatic, 0.1, 0.4).

% --------------------------------------------------
% 13. Acid Phosphatase Total
% Test ID: acid_phosphatase_total | Unit: Bodansky units/mL
% --------------------------------------------------
disease(low_acid_phosphatase_total, acid_phosphatase_total, 0.5, 2.0).
disease(high_acid_phosphatase_total, acid_phosphatase_total, 0.5, 2.0).

% --------------------------------------------------
% 14. ACTH
% Test ID: acth | Unit: pg/mL
% --------------------------------------------------
disease(low_acth, acth, 10, 60).
disease(high_acth, acth, 10, 60).

% --------------------------------------------------
% 15. Antidiuretic Hormone (ADH / Vasopressin)
% Test ID: adh | Unit: pg/mL
% --------------------------------------------------
disease(low_adh, adh, 0, 4.7).
disease(high_adh, adh, 0, 4.7).

% --------------------------------------------------
% 16. Adiponectin
% Test ID: adiponectin | Unit: mcg/mL
% --------------------------------------------------
disease(low_adiponectin, adiponectin, 5, 30).
disease(high_adiponectin, adiponectin, 5, 30).

% --------------------------------------------------
% 17. Asymmetric Dimethylarginine (ADMA)
% Test ID: adma | Unit: umol/L
% --------------------------------------------------
disease(low_adma, adma, 0.4, 0.75).
disease(high_adma, adma, 0.4, 0.75).

% --------------------------------------------------
% 18. Alpha-Fetoprotein (AFP)
% Test ID: afp | Unit: ng/mL
% --------------------------------------------------
disease(low_afp, afp, 0, 10).
disease(high_afp, afp, 0, 10).

% --------------------------------------------------
% 19. Albumin
% Test ID: albumin | Unit: g/dL
% --------------------------------------------------
disease(hypoalbuminemia, albumin, 3.5, 5.0).
disease(high_albumin_indicator, albumin, 3.5, 5.0).

% --------------------------------------------------
% 20. Albumin Globulin Ratio
% Test ID: albumin_globulin_ratio | Unit: ratio
% --------------------------------------------------
disease(low_albumin_globulin_ratio, albumin_globulin_ratio, 1.1, 2.5).
disease(high_albumin_globulin_ratio, albumin_globulin_ratio, 1.1, 2.5).

% --------------------------------------------------
% 21. Aldolase
% Test ID: aldolase | Unit: U/L
% --------------------------------------------------
disease(low_aldolase, aldolase, 1, 7.5).
disease(high_aldolase, aldolase, 1, 7.5).

% --------------------------------------------------
% 22. Aldosterone, Serum (morning, age 11+)
% Test ID: aldosterone | Unit: ng/dL
% Aliases: plasma_aldosterone
% --------------------------------------------------
disease(high_aldosterone, aldosterone, 0, 21).

% --------------------------------------------------
% 23. Alkaline Phosphatase (ALP)
% Test ID: alp | Unit: U/L
% --------------------------------------------------
disease(low_alp, alp, 50, 100).
disease(high_alp, alp, 50, 100).

% --------------------------------------------------
% 24. Alpha-1 Acid Glycoprotein
% Test ID: alpha1_acid_glycoprotein | Unit: mg/dL
% --------------------------------------------------
disease(low_alpha1_acid_glycoprotein, alpha1_acid_glycoprotein, 50, 120).
disease(high_alpha1_acid_glycoprotein, alpha1_acid_glycoprotein, 50, 120).

% --------------------------------------------------
% 25. Alpha-1-Antitrypsin, Serum
% Test ID: alpha1_antitrypsin | Unit: mg/dL
% --------------------------------------------------
disease(low_alpha1_antitrypsin, alpha1_antitrypsin, 100, 190).
disease(high_alpha1_antitrypsin, alpha1_antitrypsin, 100, 190).

% --------------------------------------------------
% 26. Alpha1 Globulin
% Test ID: alpha1_globulin | Unit: g/dL
% --------------------------------------------------
disease(low_alpha1_globulin, alpha1_globulin, 0.2, 0.4).
disease(high_alpha1_globulin, alpha1_globulin, 0.2, 0.4).

% --------------------------------------------------
% 27. Alpha2 Antiplasmin Activity
% Test ID: alpha2_antiplasmin | Unit: %
% Aliases: alpha2_antiplasmin_activity
% --------------------------------------------------
disease(low_alpha2_antiplasmin_activity, alpha2_antiplasmin, 75, 115).
disease(high_alpha2_antiplasmin_activity, alpha2_antiplasmin, 75, 115).

% --------------------------------------------------
% 28. Alpha2 Globulin
% Test ID: alpha2_globulin | Unit: g/dL
% --------------------------------------------------
disease(low_alpha2_globulin, alpha2_globulin, 0.5, 0.9).
disease(high_alpha2_globulin, alpha2_globulin, 0.5, 0.9).

% --------------------------------------------------
% 29. Alpha-2 Macroglobulin
% Test ID: alpha2_macroglobulin | Unit: mg/dL
% --------------------------------------------------
disease(low_alpha2_macroglobulin, alpha2_macroglobulin, 130, 300).
disease(high_alpha2_macroglobulin, alpha2_macroglobulin, 130, 300).

% --------------------------------------------------
% 30. Alpha Amino Nitrogen Urine
% Test ID: alpha_amino_nitrogen_urine | Unit: mg/24 hr
% --------------------------------------------------
disease(low_alpha_amino_nitrogen_urine, alpha_amino_nitrogen_urine, 100, 290).
disease(high_alpha_amino_nitrogen_urine, alpha_amino_nitrogen_urine, 100, 290).

% --------------------------------------------------
% 31. Alanine Aminotransferase (ALT)
% Test ID: alt | Unit: U/L
% --------------------------------------------------
disease(low_alt_indicator, alt, 7, 55, male).
disease(low_alt_indicator, alt, 7, 45, female).
disease(high_alt_indicator, alt, 7, 55, male).
disease(high_alt_indicator, alt, 7, 45, female).

% --------------------------------------------------
% 32. Alveolar-Arterial Oxygen Gradient
% Test ID: alveolar_arterial_gradient | Unit: mmHg
% --------------------------------------------------
disease(low_alveolar_arterial_gradient, alveolar_arterial_gradient, 5, 25).
disease(high_alveolar_arterial_gradient, alveolar_arterial_gradient, 5, 25).

% --------------------------------------------------
% 33. Anti-Mullerian Hormone (AMH)
% Test ID: amh | Unit: ng/mL
% --------------------------------------------------
disease(low_amh, amh, 1.0, 4.0, female).
disease(high_amh, amh, 1.0, 4.0, female).

% --------------------------------------------------
% 34. Amino Acids Urine 24h
% Test ID: amino_acids_urine_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_amino_acids_urine_24h, amino_acids_urine_24h, 200, 400).
disease(high_amino_acids_urine_24h, amino_acids_urine_24h, 200, 400).

% --------------------------------------------------
% 35. Ammonia
% Test ID: ammonia | Unit: mcg/dL
% --------------------------------------------------
disease(low_ammonia, ammonia, 10, 80).
disease(high_ammonia, ammonia, 10, 80).

% --------------------------------------------------
% 36. Amylase
% Test ID: amylase | Unit: U/L
% --------------------------------------------------
disease(low_amylase, amylase, 30, 125).
disease(high_amylase, amylase, 30, 125).

% --------------------------------------------------
% 37. Amylase Urine
% Test ID: amylase_urine | Unit: U/hr
% --------------------------------------------------
disease(low_amylase_urine, amylase_urine, 1, 17).
disease(high_amylase_urine, amylase_urine, 1, 17).

% --------------------------------------------------
% 38. Androstenedione
% Test ID: androstenedione | Unit: ng/dL
% --------------------------------------------------
disease(low_androstenedione, androstenedione, 40, 150, male).
disease(low_androstenedione, androstenedione, 30, 200, female).
disease(high_androstenedione, androstenedione, 40, 150, male).
disease(high_androstenedione, androstenedione, 30, 200, female).

% --------------------------------------------------
% 39. Anhydroglucitol 1 5
% Test ID: anhydroglucitol_1_5 | Unit: mcg/mL
% --------------------------------------------------
disease(low_anhydroglucitol_1_5, anhydroglucitol_1_5, 10.7, 32, male).
disease(low_anhydroglucitol_1_5, anhydroglucitol_1_5, 6.8, 29.3, female).
disease(high_anhydroglucitol_1_5, anhydroglucitol_1_5, 10.7, 32, male).
disease(high_anhydroglucitol_1_5, anhydroglucitol_1_5, 6.8, 29.3, female).

% --------------------------------------------------
% 40. Anion Gap
% Test ID: anion_gap | Unit: mmol/L
% --------------------------------------------------
disease(low_anion_gap, anion_gap, 8, 16).
disease(high_anion_gap, anion_gap, 8, 16).

% --------------------------------------------------
% 41. Beta2 Glycoprotein Igg
% Test ID: anti_beta2_glycoprotein_igg | Unit: SGU
% Aliases: beta2_glycoprotein_igg
% --------------------------------------------------
disease(high_beta2_glycoprotein_igg, anti_beta2_glycoprotein_igg, 0, 21).

% --------------------------------------------------
% 42. Anticardiolipin Igg
% Test ID: anti_cardiolipin_igg | Unit: GPL
% Aliases: anticardiolipin_igg
% --------------------------------------------------
disease(high_anticardiolipin_igg, anti_cardiolipin_igg, 0, 20).

% --------------------------------------------------
% 43. Anticardiolipin Igm
% Test ID: anti_cardiolipin_igm | Unit: MPL
% Aliases: anticardiolipin_igm
% --------------------------------------------------
disease(high_anticardiolipin_igm, anti_cardiolipin_igm, 0, 20).

% --------------------------------------------------
% 44. Anti-CCP Antibodies
% Test ID: anti_ccp | Unit: U/mL
% --------------------------------------------------
disease(high_anti_ccp, anti_ccp, 0, 20).

% --------------------------------------------------
% 45. Anti-DNase B
% Test ID: anti_dnase_b | Unit: U/mL
% --------------------------------------------------
disease(low_anti_dnase_b, anti_dnase_b, 0, 200).
disease(high_anti_dnase_b, anti_dnase_b, 0, 200).

% --------------------------------------------------
% 46. Anti-dsDNA
% Test ID: anti_dsdna | Unit: IU/mL
% --------------------------------------------------
disease(low_anti_dsdna, anti_dsdna, 0, 30).
disease(high_anti_dsdna, anti_dsdna, 0, 30).

% --------------------------------------------------
% 47. Anti F Actin
% Test ID: anti_f_actin | Unit: titer, as the denominator (1:80 = 80)
% --------------------------------------------------
disease(high_anti_f_actin, anti_f_actin, 0, 80).

% --------------------------------------------------
% 48. Anti-GAD Antibody
% Test ID: anti_gad | Unit: U/mL
% --------------------------------------------------
disease(low_anti_gad, anti_gad, 0, 5).
disease(high_anti_gad, anti_gad, 0, 5).

% --------------------------------------------------
% 49. Anti-GBM Antibody
% Test ID: anti_gbm | Unit: U/mL
% --------------------------------------------------
disease(low_anti_gbm, anti_gbm, 0, 20).
disease(high_anti_gbm, anti_gbm, 0, 20).

% --------------------------------------------------
% 50. Anti Histone
% Test ID: anti_histone | Unit: titer, as the denominator (1:16 = 16)
% --------------------------------------------------
disease(high_anti_histone, anti_histone, 0, 16).

% --------------------------------------------------
% 51. Anti-Jo-1
% Test ID: anti_jo1 | Unit: U/mL
% --------------------------------------------------
disease(low_anti_jo1, anti_jo1, 0, 20).
disease(high_anti_jo1, anti_jo1, 0, 20).

% --------------------------------------------------
% 52. Anti Lkm
% Test ID: anti_lkm | Unit: titer, as the denominator (1:20 = 20)
% --------------------------------------------------
disease(high_anti_lkm, anti_lkm, 0, 20).

% --------------------------------------------------
% 53. Anti Mag
% Test ID: anti_mag | Unit: titer, as the denominator (1:1600 = 1600)
% --------------------------------------------------
disease(high_anti_mag, anti_mag, 0, 1600).

% --------------------------------------------------
% 54. Antimitochondrial Antibodies
% Test ID: anti_mitochondrial_antibody | Unit: titer, as the denominator (1:5 = 5)
% Aliases: antimitochondrial_antibodies
% --------------------------------------------------
disease(high_antimitochondrial_antibodies, anti_mitochondrial_antibody, 0, 5).

% --------------------------------------------------
% 55. Anti Myeloperoxidase
% Test ID: anti_mpo | Unit: U
% Aliases: anti_myeloperoxidase
% --------------------------------------------------
disease(high_anti_myeloperoxidase, anti_mpo, 0, 1.0).

% --------------------------------------------------
% 56. Anti Pla2r
% Test ID: anti_pla2r | Unit: RU/mL
% --------------------------------------------------
disease(high_anti_pla2r, anti_pla2r, 0, 14).

% --------------------------------------------------
% 57. Anti-PR3 (c-ANCA)
% Test ID: anti_pr3 | Unit: U/mL
% --------------------------------------------------
disease(low_anti_pr3, anti_pr3, 0, 20).
disease(high_anti_pr3, anti_pr3, 0, 20).

% --------------------------------------------------
% 58. Anti Rnp
% Test ID: anti_rnp | Unit: CU
% --------------------------------------------------
disease(high_anti_rnp, anti_rnp, 0, 20).

% --------------------------------------------------
% 59. Anti-Scl-70
% Test ID: anti_scl70 | Unit: U/mL
% --------------------------------------------------
disease(low_anti_scl70, anti_scl70, 0, 20).
disease(high_anti_scl70, anti_scl70, 0, 20).

% --------------------------------------------------
% 60. Anti-Smith Antibody
% Test ID: anti_sm | Unit: U/mL
% --------------------------------------------------
disease(low_anti_sm, anti_sm, 0, 20).
disease(high_anti_sm, anti_sm, 0, 20).

% --------------------------------------------------
% 61. Anti Smooth Muscle
% Test ID: anti_smooth_muscle_antibody | Unit: titer, as the denominator (1:80 = 80)
% Aliases: anti_smooth_muscle
% --------------------------------------------------
disease(high_anti_smooth_muscle, anti_smooth_muscle_antibody, 0, 80).

% --------------------------------------------------
% 62. Anti-SSA/Ro
% Test ID: anti_ssa_ro | Unit: U/mL
% --------------------------------------------------
disease(low_anti_ssa_ro, anti_ssa_ro, 0, 20).
disease(high_anti_ssa_ro, anti_ssa_ro, 0, 20).

% --------------------------------------------------
% 63. Anti Ssa Ssb
% Test ID: anti_ssa_ssb | Unit: CU
% --------------------------------------------------
disease(high_anti_ssa_ssb, anti_ssa_ssb, 0, 20).

% --------------------------------------------------
% 64. Anti-SSB/La
% Test ID: anti_ssb_la | Unit: U/mL
% --------------------------------------------------
disease(low_anti_ssb_la, anti_ssb_la, 0, 20).
disease(high_anti_ssb_la, anti_ssb_la, 0, 20).

% --------------------------------------------------
% 65. Anti-Streptolysin O (ASO)
% Test ID: anti_streptolysin_o | Unit: IU/mL
% Aliases: aso_titer
% --------------------------------------------------
disease(high_aso, anti_streptolysin_o, 0, 530).

% --------------------------------------------------
% 66. Thyroglobulin Antibodies
% Test ID: anti_thyroglobulin_ab | Unit: IU/mL
% Aliases: thyroglobulin_antibody
% --------------------------------------------------
disease(high_anti_tg_ab, anti_thyroglobulin_ab, 0, 0.9).

% --------------------------------------------------
% 67. Thyroid Peroxidase (TPO) Antibodies
% Test ID: anti_tpo_antibody | Unit: IU/mL
% Aliases: tpo_antibodies
% --------------------------------------------------
disease(high_tpo_ab, anti_tpo_antibody, 0, 9.0).

% --------------------------------------------------
% 68. Anti-Xa Activity
% Test ID: anti_xa_activity | Unit: IU/mL
% --------------------------------------------------
disease(low_anti_xa_activity, anti_xa_activity, 0, 0.1).
disease(high_anti_xa_activity, anti_xa_activity, 0, 0.1).

% --------------------------------------------------
% 69. Antinuclear Antibodies
% Test ID: antinuclear_antibodies | Unit: titer, as the denominator (1:40 = 40)
% --------------------------------------------------
disease(high_antinuclear_antibodies, antinuclear_antibodies, 0, 40).

% --------------------------------------------------
% 70. Antithrombin Activity
% Test ID: antithrombin | Unit: %
% --------------------------------------------------
disease(low_antithrombin, antithrombin, 80, 120).
disease(high_antithrombin, antithrombin, 80, 120).

% --------------------------------------------------
% 71. Apolipoprotein A1
% Test ID: apolipoprotein_a1 | Unit: mg/dL
% --------------------------------------------------
disease(low_apolipoprotein_a1, apolipoprotein_a1, 110, 180, male).
disease(low_apolipoprotein_a1, apolipoprotein_a1, 110, 205, female).
disease(high_apolipoprotein_a1, apolipoprotein_a1, 110, 180, male).
disease(high_apolipoprotein_a1, apolipoprotein_a1, 110, 205, female).

% --------------------------------------------------
% 72. Apolipoprotein B (desirable)
% Test ID: apolipoprotein_b | Unit: mg/dL
% --------------------------------------------------
disease(high_apob, apolipoprotein_b, 0, 90).

% --------------------------------------------------
% 73. Apolipoprotein C2
% Test ID: apolipoprotein_c2 | Unit: mg/dL
% --------------------------------------------------
disease(low_apolipoprotein_c2, apolipoprotein_c2, 3, 8).
disease(high_apolipoprotein_c2, apolipoprotein_c2, 3, 8).

% --------------------------------------------------
% 74. Activated Partial Thromboplastin Time (aPTT)
% Test ID: aptt | Unit: seconds
% --------------------------------------------------
disease(low_aptt, aptt, 20, 40).
disease(high_aptt, aptt, 20, 40).

% --------------------------------------------------
% 75. Arterial Oxygen Saturation (SaO2)
% Test ID: arterial_o2_saturation | Unit: %
% --------------------------------------------------
disease(low_arterial_o2_sat, arterial_o2_saturation, 95, 100).

% --------------------------------------------------
% 76. Arterial Blood pH
% Test ID: arterial_ph | Unit: pH
% --------------------------------------------------
disease(low_arterial_ph, arterial_ph, 7.35, 7.45).
disease(high_arterial_ph, arterial_ph, 7.35, 7.45).

% --------------------------------------------------
% 77. Ascitic Fluid White Blood Cells
% Test ID: ascitic_wbc | Unit: cells/uL
% --------------------------------------------------
disease(low_ascitic_wbc, ascitic_wbc, 0, 250).
disease(high_ascitic_wbc, ascitic_wbc, 0, 250).

% --------------------------------------------------
% 78. Aspartate Aminotransferase (AST)
% Test ID: ast | Unit: U/L
% --------------------------------------------------
disease(low_ast_indicator, ast, 8, 48, male).
disease(low_ast_indicator, ast, 8, 43, female).
disease(high_ast_indicator, ast, 8, 48, male).
disease(high_ast_indicator, ast, 8, 43, female).

% --------------------------------------------------
% 79. AST/ALT Ratio
% Test ID: ast_alt_ratio | Unit: ratio
% --------------------------------------------------
disease(low_ast_alt_ratio, ast_alt_ratio, 0.7, 1.4).
disease(high_ast_alt_ratio, ast_alt_ratio, 0.7, 1.4).

% --------------------------------------------------
% 80. Band Neutrophils
% Test ID: band_neutrophils | Unit: %
% --------------------------------------------------
disease(low_band_neutrophils, band_neutrophils, 0, 5).
disease(high_band_neutrophils, band_neutrophils, 0, 5).

% --------------------------------------------------
% 81. Base Excess, Arterial
% Test ID: base_excess | Unit: mmol/L
% --------------------------------------------------
disease(low_base_excess, base_excess, -2, 3).
disease(high_base_excess, base_excess, -2, 3).

% --------------------------------------------------
% 82. Basophils
% Test ID: basophils | Unit: %
% --------------------------------------------------
disease(low_basophils, basophils, 0, 3).
disease(high_basophils, basophils, 0, 3).

% --------------------------------------------------
% 83. Beta2 Glycoprotein Igm
% Test ID: beta2_glycoprotein_igm | Unit: SMU
% --------------------------------------------------
disease(high_beta2_glycoprotein_igm, beta2_glycoprotein_igm, 0, 21).

% --------------------------------------------------
% 84. Beta-2 Microglobulin, Serum
% Test ID: beta2_microglobulin | Unit: mg/L
% --------------------------------------------------
disease(high_beta2_microglobulin, beta2_microglobulin, 0, 2.4).

% --------------------------------------------------
% 85. Beta D Glucan
% Test ID: beta_d_glucan | Unit: pg/mL
% --------------------------------------------------
disease(high_beta_d_glucan, beta_d_glucan, 0, 60).

% --------------------------------------------------
% 86. Beta Globulin
% Test ID: beta_globulin | Unit: g/dL
% --------------------------------------------------
disease(low_beta_globulin, beta_globulin, 0.6, 1.1).
disease(high_beta_globulin, beta_globulin, 0.6, 1.1).

% --------------------------------------------------
% 87. Beta-hCG, non-pregnant premenopausal females
% Test ID: beta_hcg | Unit: IU/L
% --------------------------------------------------
disease(high_hcg, beta_hcg, 0, 1.0, female).

% --------------------------------------------------
% 88. Beta-Hydroxybutyrate, Serum
% Test ID: beta_hydroxybutyrate | Unit: mmol/L
% --------------------------------------------------
disease(high_beta_hydroxybutyrate, beta_hydroxybutyrate, 0, 0.27).

% --------------------------------------------------
% 89. Bicarbonate
% Test ID: bicarbonate | Unit: mmol/L
% --------------------------------------------------
disease(low_bicarbonate, bicarbonate, 22, 28).
disease(high_bicarbonate, bicarbonate, 22, 28).

% --------------------------------------------------
% 90. Bioavailable Testosterone
% Test ID: bioavailable_testosterone | Unit: ng/dL
% --------------------------------------------------
disease(low_bioavailable_testosterone, bioavailable_testosterone, 0.5, 8.5, female).
disease(high_bioavailable_testosterone, bioavailable_testosterone, 0.5, 8.5, female).

% --------------------------------------------------
% 91. Biotin
% Test ID: biotin | Unit: ng/L
% --------------------------------------------------
disease(low_biotin, biotin, 200, 500).
disease(high_biotin, biotin, 200, 500).

% --------------------------------------------------
% 92. Bleeding Time
% Test ID: bleeding_time | Unit: minutes
% --------------------------------------------------
disease(low_bleeding_time, bleeding_time, 2, 9).
disease(high_bleeding_time, bleeding_time, 2, 9).

% --------------------------------------------------
% 93. Blood Cadmium
% Test ID: blood_cadmium | Unit: mcg/L
% --------------------------------------------------
disease(low_blood_cadmium, blood_cadmium, 0, 5).
disease(high_blood_cadmium, blood_cadmium, 0, 5).

% --------------------------------------------------
% 94. Blood Ethanol
% Test ID: blood_ethanol | Unit: mg/dL
% --------------------------------------------------
disease(low_blood_ethanol, blood_ethanol, 0, 10).
disease(high_blood_ethanol, blood_ethanol, 0, 10).

% --------------------------------------------------
% 95. Lead, Blood
% Test ID: blood_lead | Unit: mcg/dL
% --------------------------------------------------
disease(high_lead, blood_lead, 0, 3.5).

% --------------------------------------------------
% 96. Blood Manganese
% Test ID: blood_manganese | Unit: mcg/L
% --------------------------------------------------
disease(low_blood_manganese, blood_manganese, 4, 15).
disease(high_blood_manganese, blood_manganese, 4, 15).

% --------------------------------------------------
% 97. Blood Mercury
% Test ID: blood_mercury | Unit: mcg/L
% --------------------------------------------------
disease(low_blood_mercury, blood_mercury, 0, 10).
disease(high_blood_mercury, blood_mercury, 0, 10).

% --------------------------------------------------
% 98. Brain Natriuretic Peptide (BNP)
% Test ID: bnp | Unit: pg/mL
% --------------------------------------------------
disease(low_bnp, bnp, 0, 100).
disease(high_bnp, bnp, 0, 100).

% --------------------------------------------------
% 99. Body Fat Percentage
% Test ID: body_fat_percentage | Unit: %
% --------------------------------------------------
disease(low_body_fat_percentage, body_fat_percentage, 8, 24, male).
disease(low_body_fat_percentage, body_fat_percentage, 21, 36, female).
disease(high_body_fat_percentage, body_fat_percentage, 8, 24, male).
disease(high_body_fat_percentage, body_fat_percentage, 21, 36, female).

% --------------------------------------------------
% 100. Body Mass Index (BMI)
% Test ID: body_mass_index | Unit: kg/m2
% --------------------------------------------------
disease(low_body_mass_index, body_mass_index, 18.5, 24.9).
disease(high_body_mass_index, body_mass_index, 18.5, 24.9).

% --------------------------------------------------
% 101. Body Temperature
% Test ID: body_temperature | Unit: degrees Celsius
% --------------------------------------------------
disease(low_body_temperature, body_temperature, 36.1, 37.2).
disease(high_body_temperature, body_temperature, 36.1, 37.2).

% --------------------------------------------------
% 102. Bone-Specific Alkaline Phosphatase
% Test ID: bone_specific_alp | Unit: mcg/L
% --------------------------------------------------
disease(low_bone_specific_alp, bone_specific_alp, 6, 20).
disease(high_bone_specific_alp, bone_specific_alp, 6, 20).

% --------------------------------------------------
% 103. Blood Urea Nitrogen (BUN)
% Test ID: bun | Unit: mg/dL
% --------------------------------------------------
disease(low_bun_indicator, bun, 8, 24, male).
disease(low_bun_indicator, bun, 6, 21, female).
disease(high_bun_indicator, bun, 8, 24, male).
disease(high_bun_indicator, bun, 6, 21, female).

% --------------------------------------------------
% 104. BUN / Creatinine Ratio
% Test ID: bun_creatinine_ratio | Unit: ratio
% --------------------------------------------------
disease(low_bun_creatinine_ratio, bun_creatinine_ratio, 10, 20).
disease(high_bun_creatinine_ratio, bun_creatinine_ratio, 10, 20).

% --------------------------------------------------
% 105. C1 Esterase Inhibitor Antigen
% Test ID: c1_esterase_inhibitor_antigen | Unit: mg/dL
% --------------------------------------------------
disease(low_c1_esterase_inhibitor_antigen, c1_esterase_inhibitor_antigen, 21, 39).
disease(high_c1_esterase_inhibitor_antigen, c1_esterase_inhibitor_antigen, 21, 39).

% --------------------------------------------------
% 106. C1 Esterase Inhibitor Function
% Test ID: c1_esterase_inhibitor_function | Unit: %
% --------------------------------------------------
disease(low_c1_esterase_inhibitor_function, c1_esterase_inhibitor_function, 70, 130).
disease(high_c1_esterase_inhibitor_function, c1_esterase_inhibitor_function, 70, 130).

% --------------------------------------------------
% 107. Complement C3
% Test ID: c3 | Unit: mg/dL
% --------------------------------------------------
disease(low_c3, c3, 100, 233).
disease(high_c3, c3, 100, 233).

% --------------------------------------------------
% 108. Complement C4
% Test ID: c4 | Unit: mg/dL
% --------------------------------------------------
disease(low_c4, c4, 14, 48).
disease(high_c4, c4, 14, 48).

% --------------------------------------------------
% 109. C-Peptide
% Test ID: c_peptide | Unit: ng/mL
% --------------------------------------------------
disease(low_c_peptide, c_peptide, 0.8, 3.1).
disease(high_c_peptide, c_peptide, 0.8, 3.1).

% --------------------------------------------------
% 110. CA 125 (females)
% Test ID: ca125 | Unit: U/mL
% --------------------------------------------------
disease(high_ca125, ca125, 0, 46, female).

% --------------------------------------------------
% 111. CA 15-3
% Test ID: ca153 | Unit: U/mL
% --------------------------------------------------
disease(high_ca153, ca153, 0, 30).

% --------------------------------------------------
% 112. CA 19-9
% Test ID: ca199 | Unit: U/mL
% --------------------------------------------------
disease(high_ca199, ca199, 0, 35).

% --------------------------------------------------
% 113. Cancer Antigen 72-4 (CA 72-4)
% Test ID: ca724 | Unit: U/mL
% --------------------------------------------------
disease(low_ca724, ca724, 0, 6.9).
disease(high_ca724, ca724, 0, 6.9).

% --------------------------------------------------
% 114. Ca 27 29
% Test ID: ca_27_29 | Unit: U/mL
% --------------------------------------------------
disease(high_ca_27_29, ca_27_29, 0, 38).

% --------------------------------------------------
% 115. Calcitonin, Serum
% Test ID: calcitonin | Unit: pg/mL
% --------------------------------------------------
disease(high_calcitonin, calcitonin, 0, 8.4, male).
disease(high_calcitonin, calcitonin, 0, 5.0, female).

% --------------------------------------------------
% 116. Calcitriol (1,25-dihydroxy vitamin D)
% Test ID: calcitriol | Unit: pg/mL
% --------------------------------------------------
disease(low_calcitriol, calcitriol, 18, 72).
disease(high_calcitriol, calcitriol, 18, 72).

% --------------------------------------------------
% 117. Calcium
% Test ID: calcium | Unit: mg/dL
% --------------------------------------------------
disease(hypocalcemia, calcium, 8.5, 10.2).
disease(hypercalcemia, calcium, 8.5, 10.2).

% --------------------------------------------------
% 118. Carbamazepine
% Test ID: carbamazepine | Unit: mcg/mL
% --------------------------------------------------
disease(low_carbamazepine, carbamazepine, 4, 12).
disease(high_carbamazepine, carbamazepine, 4, 12).

% --------------------------------------------------
% 119. Carboxyhemoglobin, Blood (non-smokers)
% Test ID: carboxyhemoglobin | Unit: % saturation
% --------------------------------------------------
disease(high_carboxyhemoglobin, carboxyhemoglobin, 0, 3.5).

% --------------------------------------------------
% 120. Carotene
% Test ID: carotene | Unit: mcg/dL
% --------------------------------------------------
disease(low_carotene, carotene, 75, 300).
disease(high_carotene, carotene, 75, 300).

% --------------------------------------------------
% 121. Cd19 Count
% Test ID: cd19_b_cells | Unit: cells/uL
% Aliases: cd19_count
% --------------------------------------------------
disease(low_cd19_count, cd19_b_cells, 208, 590).
disease(high_cd19_count, cd19_b_cells, 208, 590).

% --------------------------------------------------
% 122. Cd3 Count
% Test ID: cd3_t_cells | Unit: cells/uL
% Aliases: cd3_count
% --------------------------------------------------
disease(low_cd3_count, cd3_t_cells, 900, 3245).
disease(high_cd3_count, cd3_t_cells, 900, 3245).

% --------------------------------------------------
% 123. CD4/CD8 Ratio
% Test ID: cd4_cd8_ratio | Unit: ratio
% --------------------------------------------------
disease(low_cd4_cd8_ratio, cd4_cd8_ratio, 1, 3.6).
disease(high_cd4_cd8_ratio, cd4_cd8_ratio, 1, 3.6).

% --------------------------------------------------
% 124. CD4 T-Cell Count
% Test ID: cd4_count | Unit: cells/uL
% --------------------------------------------------
disease(low_cd4_count, cd4_count, 500, 1500).
disease(high_cd4_count, cd4_count, 500, 1500).

% --------------------------------------------------
% 125. CD8 T-Cell Count
% Test ID: cd8_count | Unit: cells/uL
% --------------------------------------------------
disease(low_cd8_count, cd8_count, 150, 1000).
disease(high_cd8_count, cd8_count, 150, 1000).

% --------------------------------------------------
% 126. Carcinoembryonic Antigen (CEA), non-smokers
% Test ID: cea | Unit: ng/mL
% Aliases: carcinoembryonic_antigen
% --------------------------------------------------
disease(high_cea, cea, 0, 3.0).

% --------------------------------------------------
% 127. Ceruloplasmin
% Test ID: ceruloplasmin | Unit: mg/dL
% --------------------------------------------------
disease(low_ceruloplasmin, ceruloplasmin, 25, 43).
disease(high_ceruloplasmin, ceruloplasmin, 25, 43).

% --------------------------------------------------
% 128. Total Complement Activity (CH50)
% Test ID: ch50 | Unit: units/mL
% --------------------------------------------------
disease(low_ch50, ch50, 110, 190).
disease(high_ch50, ch50, 110, 190).

% --------------------------------------------------
% 129. Chloride
% Test ID: chloride | Unit: mmol/L
% --------------------------------------------------
disease(hypochloremia, chloride, 95, 105).
disease(hyperchloremia, chloride, 95, 105).

% --------------------------------------------------
% 130. Cholinesterase
% Test ID: cholinesterase | Unit: U/L
% --------------------------------------------------
disease(low_cholinesterase, cholinesterase, 5000, 12000).
disease(high_cholinesterase, cholinesterase, 5000, 12000).

% --------------------------------------------------
% 131. Chromogranin A, Serum
% Test ID: chromogranin_a | Unit: ng/mL
% --------------------------------------------------
disease(high_chromogranin_a, chromogranin_a, 0, 93).

% --------------------------------------------------
% 132. Creatine Kinase (CK)
% Test ID: ck | Unit: U/L
% --------------------------------------------------
disease(low_ck, ck, 55, 170, male).
disease(low_ck, ck, 30, 135, female).
disease(high_ck, ck, 55, 170, male).
disease(high_ck, ck, 30, 135, female).

% --------------------------------------------------
% 133. CK-MB
% Test ID: ck_mb | Unit: % of total CK
% --------------------------------------------------
disease(low_ck_mb, ck_mb, 0, 5).
disease(high_ck_mb, ck_mb, 0, 5).

% --------------------------------------------------
% 134. Coenzyme Q10
% Test ID: coenzyme_q10 | Unit: mcg/mL
% --------------------------------------------------
disease(low_coenzyme_q10, coenzyme_q10, 0.5, 1.5).
disease(high_coenzyme_q10, coenzyme_q10, 0.5, 1.5).

% --------------------------------------------------
% 135. Cold Agglutinin Titer
% Test ID: cold_agglutinin_titer | Unit: titer, as the denominator (1:64 = 64)
% --------------------------------------------------
disease(high_cold_agglutinin_titer, cold_agglutinin_titer, 0, 64).

% --------------------------------------------------
% 136. Controlled Attenuation Parameter (CAP)
% Test ID: controlled_attenuation_parameter | Unit: dB/m
% --------------------------------------------------
disease(low_controlled_attenuation_parameter, controlled_attenuation_parameter, 100, 248).
disease(high_controlled_attenuation_parameter, controlled_attenuation_parameter, 100, 248).

% --------------------------------------------------
% 137. Coproporphyrin Blood
% Test ID: coproporphyrin_blood | Unit: mcg/dL
% --------------------------------------------------
disease(high_coproporphyrin_blood, coproporphyrin_blood, 0, 2).

% --------------------------------------------------
% 138. Cortisol After 1mg Dexamethasone
% Test ID: cortisol_after_1mg_dexamethasone | Unit: mcg/dL
% --------------------------------------------------
disease(high_cortisol_after_1mg_dexamethasone, cortisol_after_1mg_dexamethasone, 0, 1.8).

% --------------------------------------------------
% 139. Creatinine
% Test ID: creatinine | Unit: mg/dL
% --------------------------------------------------
disease(low_creatinine_indicator, creatinine, 0.74, 1.35, male).
disease(low_creatinine_indicator, creatinine, 0.59, 1.04, female).
disease(high_creatinine_indicator, creatinine, 0.74, 1.35, male).
disease(high_creatinine_indicator, creatinine, 0.59, 1.04, female).

% --------------------------------------------------
% 140. Creatinine Clearance
% Test ID: creatinine_clearance | Unit: mL/min
% --------------------------------------------------
disease(low_creatinine_clearance, creatinine_clearance, 97, 137, male).
disease(low_creatinine_clearance, creatinine_clearance, 88, 128, female).
disease(high_creatinine_clearance, creatinine_clearance, 97, 137, male).
disease(high_creatinine_clearance, creatinine_clearance, 88, 128, female).

% --------------------------------------------------
% 141. C-Reactive Protein (CRP)
% Test ID: crp | Unit: mg/L
% --------------------------------------------------
disease(low_crp, crp, 0, 5).
disease(high_crp, crp, 0, 5).

% --------------------------------------------------
% 142. CSF Adenosine Deaminase
% Test ID: csf_adenosine_deaminase | Unit: U/L
% --------------------------------------------------
disease(low_csf_adenosine_deaminase, csf_adenosine_deaminase, 0, 9).
disease(high_csf_adenosine_deaminase, csf_adenosine_deaminase, 0, 9).

% --------------------------------------------------
% 143. CSF Albumin
% Test ID: csf_albumin | Unit: mg/dL
% --------------------------------------------------
disease(low_csf_albumin, csf_albumin, 10, 30).
disease(high_csf_albumin, csf_albumin, 10, 30).

% --------------------------------------------------
% 144. Csf Chloride
% Test ID: csf_chloride | Unit: mmol/L
% --------------------------------------------------
disease(low_csf_chloride, csf_chloride, 118, 132).
disease(high_csf_chloride, csf_chloride, 118, 132).

% --------------------------------------------------
% 145. Csf Gamma Globulin
% Test ID: csf_gamma_globulin | Unit: mg/dL
% --------------------------------------------------
disease(low_csf_gamma_globulin, csf_gamma_globulin, 6.1, 8.3).
disease(high_csf_gamma_globulin, csf_gamma_globulin, 6.1, 8.3).

% --------------------------------------------------
% 146. CSF Glucose
% Test ID: csf_glucose | Unit: mg/dL
% --------------------------------------------------
disease(low_csf_glucose, csf_glucose, 40, 70).
disease(high_csf_glucose, csf_glucose, 40, 70).

% --------------------------------------------------
% 147. CSF IgG Index
% Test ID: csf_igg_index | Unit: ratio
% --------------------------------------------------
disease(low_csf_igg_index, csf_igg_index, 0, 0.7).
disease(high_csf_igg_index, csf_igg_index, 0, 0.7).

% --------------------------------------------------
% 148. Csf Lactate
% Test ID: csf_lactate | Unit: mmol/L
% --------------------------------------------------
disease(low_csf_lactate, csf_lactate, 1.1, 2.4).
disease(high_csf_lactate, csf_lactate, 1.1, 2.4).

% --------------------------------------------------
% 149. Csf Myelin Basic Protein
% Test ID: csf_myelin_basic_protein | Unit: ng/mL
% --------------------------------------------------
disease(high_csf_myelin_basic_protein, csf_myelin_basic_protein, 0, 4).

% --------------------------------------------------
% 150. CSF Opening Pressure
% Test ID: csf_opening_pressure | Unit: mmH2O
% --------------------------------------------------
disease(low_csf_opening_pressure, csf_opening_pressure, 70, 200).
disease(high_csf_opening_pressure, csf_opening_pressure, 70, 200).

% --------------------------------------------------
% 151. Cerebrospinal Fluid pH
% Test ID: csf_ph | Unit: pH
% --------------------------------------------------
disease(low_csf_ph, csf_ph, 7.31, 7.34).
disease(high_csf_ph, csf_ph, 7.31, 7.34).

% --------------------------------------------------
% 152. Csf Protein
% Test ID: csf_protein | Unit: mg/dL
% --------------------------------------------------
disease(low_csf_protein, csf_protein, 15, 45).
disease(high_csf_protein, csf_protein, 15, 45).

% --------------------------------------------------
% 153. CSF Red Blood Cells
% Test ID: csf_rbc | Unit: cells/uL
% --------------------------------------------------
disease(low_csf_rbc, csf_rbc, 0, 5).
disease(high_csf_rbc, csf_rbc, 0, 5).

% --------------------------------------------------
% 154. CSF White Blood Cells
% Test ID: csf_wbc | Unit: cells/uL
% --------------------------------------------------
disease(high_csf_wbc, csf_wbc, 0, 5).

% --------------------------------------------------
% 155. Serum CTX (C-telopeptide)
% Test ID: ctx_serum | Unit: ng/mL
% --------------------------------------------------
disease(low_ctx_serum, ctx_serum, 0.1, 0.7).
disease(high_ctx_serum, ctx_serum, 0.1, 0.7).

% --------------------------------------------------
% 156. Cyclosporine
% Test ID: cyclosporine | Unit: ng/mL
% --------------------------------------------------
disease(low_cyclosporine, cyclosporine, 100, 400).
disease(high_cyclosporine, cyclosporine, 100, 400).

% --------------------------------------------------
% 157. CYFRA 21-1
% Test ID: cyfra_21_1 | Unit: ng/mL
% --------------------------------------------------
disease(low_cyfra_21_1, cyfra_21_1, 0, 3.3).
disease(high_cyfra_21_1, cyfra_21_1, 0, 3.3).

% --------------------------------------------------
% 158. D-Dimer
% Test ID: d_dimer | Unit: ng/mL
% --------------------------------------------------
disease(low_d_dimer, d_dimer, 0, 500).
disease(high_d_dimer, d_dimer, 0, 500).

% --------------------------------------------------
% 159. Delta Aminolevulinic Acid
% Test ID: delta_aminolevulinic_acid | Unit: mcg/dL
% --------------------------------------------------
disease(high_delta_aminolevulinic_acid, delta_aminolevulinic_acid, 0, 20).

% --------------------------------------------------
% 160. Dehydroepiandrosterone Sulfate (DHEA-S)
% Test ID: dhea_s | Unit: mcg/dL
% --------------------------------------------------
disease(low_dhea_s, dhea_s, 80, 560, male).
disease(low_dhea_s, dhea_s, 35, 430, female).
disease(high_dhea_s, dhea_s, 80, 560, male).
disease(high_dhea_s, dhea_s, 35, 430, female).

% --------------------------------------------------
% 161. Diastolic Blood Pressure
% Test ID: diastolic_blood_pressure | Unit: mmHg
% --------------------------------------------------
disease(low_diastolic_blood_pressure, diastolic_blood_pressure, 60, 80).
disease(high_diastolic_blood_pressure, diastolic_blood_pressure, 60, 80).

% --------------------------------------------------
% 162. Digoxin
% Test ID: digoxin | Unit: ng/mL
% --------------------------------------------------
disease(low_digoxin, digoxin, 0.8, 2.0).
disease(high_digoxin, digoxin, 0.8, 2.0).

% --------------------------------------------------
% 163. Dihydrotestosterone
% Test ID: dihydrotestosterone | Unit: ng/dL
% --------------------------------------------------
disease(low_dihydrotestosterone, dihydrotestosterone, 25, 80, male).
disease(high_dihydrotestosterone, dihydrotestosterone, 25, 80, male).

% --------------------------------------------------
% 164. Dilute Russell Viper Venom Time
% Test ID: dilute_russell_viper_venom_time | Unit: seconds
% --------------------------------------------------
disease(low_dilute_russell_viper_venom_time, dilute_russell_viper_venom_time, 33, 44).
disease(high_dilute_russell_viper_venom_time, dilute_russell_viper_venom_time, 33, 44).

% --------------------------------------------------
% 165. Direct Bilirubin, Serum
% Test ID: direct_bilirubin | Unit: mg/dL
% --------------------------------------------------
disease(high_direct_bili, direct_bilirubin, 0, 0.3).

% --------------------------------------------------
% 166. DLCO (percent predicted)
% Test ID: dlco_percent_predicted | Unit: %
% --------------------------------------------------
disease(low_dlco_percent_predicted, dlco_percent_predicted, 75, 140).
disease(high_dlco_percent_predicted, dlco_percent_predicted, 75, 140).

% --------------------------------------------------
% 167. Dilute Russell Viper Venom Time Ratio (dRVVT)
% Test ID: drvvt_ratio | Unit: ratio
% --------------------------------------------------
disease(low_drvvt_ratio, drvvt_ratio, 0.8, 1.2).
disease(high_drvvt_ratio, drvvt_ratio, 0.8, 1.2).

% --------------------------------------------------
% 168. Estimated GFR (eGFR)
% Test ID: egfr | Unit: mL/min/1.73 m2
% Note: upper value is a placeholder (no high-side disease)
% --------------------------------------------------
disease(low_egfr, egfr, 60, 200).

% --------------------------------------------------
% 169. Eosinophil Cationic Protein
% Test ID: eosinophil_cationic_protein | Unit: mcg/L
% --------------------------------------------------
disease(low_eosinophil_cationic_protein, eosinophil_cationic_protein, 0, 13.3).
disease(high_eosinophil_cationic_protein, eosinophil_cationic_protein, 0, 13.3).

% --------------------------------------------------
% 170. Eosinophils
% Test ID: eosinophils | Unit: %
% --------------------------------------------------
disease(low_eosinophils, eosinophils, 0, 6).
disease(high_eosinophils, eosinophils, 0, 6).

% --------------------------------------------------
% 171. Erythropoietin (EPO)
% Test ID: erythropoietin | Unit: mU/mL
% --------------------------------------------------
disease(low_erythropoietin, erythropoietin, 4, 26).
disease(high_erythropoietin, erythropoietin, 4, 26).

% --------------------------------------------------
% 172. Erythrocyte Sedimentation Rate (ESR)
% Test ID: esr | Unit: mm/hr
% --------------------------------------------------
disease(high_esr, esr, 0, 15, male).
disease(high_esr, esr, 0, 20, female).

% --------------------------------------------------
% 173. Estradiol
% Test ID: estradiol | Unit: pg/mL
% --------------------------------------------------
disease(low_estradiol, estradiol, 10, 40, male).
disease(low_estradiol, estradiol, 30, 400, female).
disease(high_estradiol, estradiol, 10, 40, male).
disease(high_estradiol, estradiol, 30, 400, female).

% --------------------------------------------------
% 174. Estrone
% Test ID: estrone | Unit: pg/mL
% --------------------------------------------------
disease(low_estrone, estrone, 10, 60).
disease(high_estrone, estrone, 10, 60).

% --------------------------------------------------
% 175. Euglobulin Clot Lysis Time
% Test ID: euglobulin_clot_lysis_time | Unit: hours
% --------------------------------------------------
disease(low_euglobulin_clot_lysis_time, euglobulin_clot_lysis_time, 2, 4).
disease(high_euglobulin_clot_lysis_time, euglobulin_clot_lysis_time, 2, 4).

% --------------------------------------------------
% 176. Cortisol 4pm
% Test ID: evening_cortisol | Unit: mcg/dL
% Aliases: cortisol_4pm
% --------------------------------------------------
disease(high_cortisol_4pm, evening_cortisol, 0, 10).

% --------------------------------------------------
% 177. Coagulation Factor II
% Test ID: factor_ii | Unit: %
% --------------------------------------------------
disease(low_factor_ii, factor_ii, 60, 130).
disease(high_factor_ii, factor_ii, 60, 130).

% --------------------------------------------------
% 178. Coagulation Factor IX
% Test ID: factor_ix | Unit: %
% --------------------------------------------------
disease(low_factor_ix, factor_ix, 60, 130).
disease(high_factor_ix, factor_ix, 60, 130).

% --------------------------------------------------
% 179. Coagulation Factor V
% Test ID: factor_v | Unit: %
% --------------------------------------------------
disease(low_factor_v, factor_v, 60, 130).
disease(high_factor_v, factor_v, 60, 130).

% --------------------------------------------------
% 180. Coagulation Factor VII
% Test ID: factor_vii | Unit: %
% --------------------------------------------------
disease(low_factor_vii, factor_vii, 60, 130).
disease(high_factor_vii, factor_vii, 60, 130).

% --------------------------------------------------
% 181. Coagulation Factor VIII
% Test ID: factor_viii | Unit: %
% --------------------------------------------------
disease(low_factor_viii, factor_viii, 50, 150).
disease(high_factor_viii, factor_viii, 50, 150).

% --------------------------------------------------
% 182. Coagulation Factor X
% Test ID: factor_x | Unit: %
% --------------------------------------------------
disease(low_factor_x, factor_x, 60, 130).
disease(high_factor_x, factor_x, 60, 130).

% --------------------------------------------------
% 183. Coagulation Factor XI
% Test ID: factor_xi | Unit: %
% --------------------------------------------------
disease(low_factor_xi, factor_xi, 60, 130).
disease(high_factor_xi, factor_xi, 60, 130).

% --------------------------------------------------
% 184. Coagulation Factor XII
% Test ID: factor_xii | Unit: %
% --------------------------------------------------
disease(low_factor_xii, factor_xii, 60, 130).
disease(high_factor_xii, factor_xii, 60, 130).

% --------------------------------------------------
% 185. Factor Xiii Activity
% Test ID: factor_xiii | Unit: %
% Aliases: factor_xiii_activity
% --------------------------------------------------
disease(low_factor_xiii_activity, factor_xiii, 57, 192).
disease(high_factor_xiii_activity, factor_xiii, 57, 192).

% --------------------------------------------------
% 186. Factor Xiii B Subunit
% Test ID: factor_xiii_b_subunit | Unit: U/dL
% --------------------------------------------------
disease(low_factor_xiii_b_subunit, factor_xiii_b_subunit, 60, 130).
disease(high_factor_xiii_b_subunit, factor_xiii_b_subunit, 60, 130).

% --------------------------------------------------
% 187. Fasting Blood Glucose
% Test ID: fasting_glucose | Unit: mg/dL
% --------------------------------------------------
disease(hypoglycemia_alert, fasting_glucose, 70, 99).
disease(elevated_fasting_glucose, fasting_glucose, 70, 99).

% --------------------------------------------------
% 188. Insulin, Serum
% Test ID: fasting_insulin | Unit: mcIU/mL
% Aliases: insulin
% --------------------------------------------------
disease(low_insulin, fasting_insulin, 2.6, 24.9).
disease(high_insulin, fasting_insulin, 2.6, 24.9).

% --------------------------------------------------
% 189. Fecal Calprotectin
% Test ID: fecal_calprotectin | Unit: mcg/g
% --------------------------------------------------
disease(high_fecal_calprotectin, fecal_calprotectin, 0, 50).

% --------------------------------------------------
% 190. Fecal Elastase
% Test ID: fecal_elastase | Unit: mcg/g
% --------------------------------------------------
disease(low_fecal_elastase, fecal_elastase, 200, 500).
disease(high_fecal_elastase, fecal_elastase, 200, 500).

% --------------------------------------------------
% 191. Fecal Fat 24h
% Test ID: fecal_fat_24h | Unit: g/24 hr
% --------------------------------------------------
disease(high_fecal_fat_24h, fecal_fat_24h, 0, 7).

% --------------------------------------------------
% 192. Fecal Fat (72-hour)
% Test ID: fecal_fat_72h | Unit: g/24 hr
% --------------------------------------------------
disease(low_fecal_fat_72h, fecal_fat_72h, 0, 7).
disease(high_fecal_fat_72h, fecal_fat_72h, 0, 7).

% --------------------------------------------------
% 193. Fecal Lactoferrin
% Test ID: fecal_lactoferrin | Unit: mcg/mL
% --------------------------------------------------
disease(low_fecal_lactoferrin, fecal_lactoferrin, 0, 7.25).
disease(high_fecal_lactoferrin, fecal_lactoferrin, 0, 7.25).

% --------------------------------------------------
% 194. Fecal Ph
% Test ID: fecal_ph | Unit: pH
% --------------------------------------------------
disease(low_fecal_ph, fecal_ph, 7.0, 7.5).
disease(high_fecal_ph, fecal_ph, 7.0, 7.5).

% --------------------------------------------------
% 195. Fecal Weight 24h
% Test ID: fecal_weight_24h | Unit: g/24 hr
% --------------------------------------------------
disease(high_fecal_weight_24h, fecal_weight_24h, 0, 250).

% --------------------------------------------------
% 196. Ferritin
% Test ID: ferritin | Unit: ng/mL
% --------------------------------------------------
disease(low_ferritin_indicator, ferritin, 31, 409, male).
disease(low_ferritin_indicator, ferritin, 6, 175, female).
disease(high_ferritin_indicator, ferritin, 31, 409, male).
disease(high_ferritin_indicator, ferritin, 6, 175, female).

% --------------------------------------------------
% 197. FEV1/FVC Ratio
% Test ID: fev1_fvc_ratio | Unit: %
% --------------------------------------------------
disease(low_fev1_fvc_ratio, fev1_fvc_ratio, 70, 85).
disease(high_fev1_fvc_ratio, fev1_fvc_ratio, 70, 85).

% --------------------------------------------------
% 198. FEV1 (percent predicted)
% Test ID: fev1_percent_predicted | Unit: %
% --------------------------------------------------
disease(low_fev1_percent_predicted, fev1_percent_predicted, 80, 120).
disease(high_fev1_percent_predicted, fev1_percent_predicted, 80, 120).

% --------------------------------------------------
% 199. FIB-4 Index
% Test ID: fib4_index | Unit: index
% --------------------------------------------------
disease(low_fib4_index, fib4_index, 0, 1.3).
disease(high_fib4_index, fib4_index, 0, 1.3).

% --------------------------------------------------
% 200. Fibrin Degradation Products
% Test ID: fibrin_degradation_products | Unit: mcg/mL
% --------------------------------------------------
disease(high_fibrin_degradation_products, fibrin_degradation_products, 0, 10).

% --------------------------------------------------
% 201. Fibrinogen
% Test ID: fibrinogen | Unit: mg/dL
% --------------------------------------------------
disease(low_fibrinogen, fibrinogen, 200, 400).
disease(high_fibrinogen, fibrinogen, 200, 400).

% --------------------------------------------------
% 202. Nucleotidase 5
% Test ID: five_nucleotidase | Unit: U/L
% Aliases: nucleotidase_5
% --------------------------------------------------
disease(high_nucleotidase_5, five_nucleotidase, 0, 15).

% --------------------------------------------------
% 203. Fractional Excretion of Sodium (FENa)
% Test ID: fractional_excretion_sodium | Unit: %
% --------------------------------------------------
disease(low_fractional_excretion_sodium, fractional_excretion_sodium, 1, 2).
disease(high_fractional_excretion_sodium, fractional_excretion_sodium, 1, 2).

% --------------------------------------------------
% 204. Free Carnitine
% Test ID: free_carnitine | Unit: umol/L
% --------------------------------------------------
disease(low_free_carnitine, free_carnitine, 20, 50).
disease(high_free_carnitine, free_carnitine, 20, 50).

% --------------------------------------------------
% 205. Free Kappa Light Chain, Serum
% Test ID: free_kappa_light_chain | Unit: mg/L
% Aliases: free_kappa
% --------------------------------------------------
disease(low_free_kappa, free_kappa_light_chain, 3.3, 19.4).
disease(high_free_kappa, free_kappa_light_chain, 3.3, 19.4).

% --------------------------------------------------
% 206. Free Lambda Light Chain, Serum
% Test ID: free_lambda_light_chain | Unit: mg/L
% Aliases: free_lambda
% --------------------------------------------------
disease(low_free_lambda, free_lambda_light_chain, 5.7, 26.3).
disease(high_free_lambda, free_lambda_light_chain, 5.7, 26.3).

% --------------------------------------------------
% 207. Free Triiodothyronine (Free T3)
% Test ID: free_t3 | Unit: pg/mL
% --------------------------------------------------
disease(low_free_t3, free_t3, 2.0, 4.4).
disease(high_free_t3, free_t3, 2.0, 4.4).

% --------------------------------------------------
% 208. Free Thyroxine (Free T4)
% Test ID: free_t4 | Unit: ng/dL
% --------------------------------------------------
disease(low_free_t4, free_t4, 0.9, 1.7).
disease(high_free_t4, free_t4, 0.9, 1.7).

% --------------------------------------------------
% 209. Free Testosterone
% Test ID: free_testosterone | Unit: pg/mL
% --------------------------------------------------
disease(low_free_testosterone, free_testosterone, 50, 210, male).
disease(low_free_testosterone, free_testosterone, 1, 8.5, female).
disease(high_free_testosterone, free_testosterone, 50, 210, male).
disease(high_free_testosterone, free_testosterone, 1, 8.5, female).

% --------------------------------------------------
% 210. Free Thyroxine Index
% Test ID: free_thyroxine_index | Unit: index
% --------------------------------------------------
disease(low_free_thyroxine_index, free_thyroxine_index, 5, 12).
disease(high_free_thyroxine_index, free_thyroxine_index, 5, 12).

% --------------------------------------------------
% 211. Fructosamine, Serum
% Test ID: fructosamine | Unit: umol/L
% --------------------------------------------------
disease(low_fructosamine, fructosamine, 205, 285).
disease(high_fructosamine, fructosamine, 205, 285).

% --------------------------------------------------
% 212. Follicle Stimulating Hormone (FSH), males
% Test ID: fsh | Unit: IU/L
% --------------------------------------------------
disease(low_fsh_male, fsh, 1.2, 15.8, male).
disease(high_fsh_male, fsh, 1.2, 15.8, male).

% --------------------------------------------------
% 213. FVC (percent predicted)
% Test ID: fvc_percent_predicted | Unit: %
% --------------------------------------------------
disease(low_fvc_percent_predicted, fvc_percent_predicted, 80, 120).
disease(high_fvc_percent_predicted, fvc_percent_predicted, 80, 120).

% --------------------------------------------------
% 214. G6PD Enzyme Activity
% Test ID: g6pd_activity | Unit: U/g Hb
% Aliases: g6pd
% Note: upper value from the reference range
% --------------------------------------------------
disease(low_g6pd, g6pd_activity, 7.0, 20.5).

% --------------------------------------------------
% 215. Galectin-3
% Test ID: galectin_3 | Unit: ng/mL
% --------------------------------------------------
disease(low_galectin_3, galectin_3, 0, 17.8).
disease(high_galectin_3, galectin_3, 0, 17.8).

% --------------------------------------------------
% 216. Gamma Globulin
% Test ID: gamma_globulin | Unit: g/dL
% --------------------------------------------------
disease(low_gamma_globulin, gamma_globulin, 0.7, 1.7).
disease(high_gamma_globulin, gamma_globulin, 0.7, 1.7).

% --------------------------------------------------
% 217. Gastrin, Serum (fasting)
% Test ID: gastrin | Unit: pg/mL
% --------------------------------------------------
disease(high_gastrin, gastrin, 0, 100).

% --------------------------------------------------
% 218. Gentamicin Trough
% Test ID: gentamicin_trough | Unit: mcg/mL
% --------------------------------------------------
disease(low_gentamicin_trough, gentamicin_trough, 0, 2).
disease(high_gentamicin_trough, gentamicin_trough, 0, 2).

% --------------------------------------------------
% 219. Gamma-Glutamyltransferase (GGT)
% Test ID: ggt | Unit: U/L
% --------------------------------------------------
disease(low_ggt, ggt, 8, 61, male).
disease(low_ggt, ggt, 5, 36, female).
disease(high_ggt, ggt, 8, 61, male).
disease(high_ggt, ggt, 5, 36, female).

% --------------------------------------------------
% 220. Globulin, Serum (calculated)
% Test ID: globulin | Unit: g/dL
% --------------------------------------------------
disease(low_globulin, globulin, 2.0, 3.5).
disease(high_globulin, globulin, 2.0, 3.5).

% --------------------------------------------------
% 221. Glucagon
% Test ID: glucagon | Unit: pg/mL
% --------------------------------------------------
disease(low_glucagon, glucagon, 50, 150).
disease(high_glucagon, glucagon, 50, 150).

% --------------------------------------------------
% 222. Glutamate Dehydrogenase (GLDH)
% Test ID: glutamate_dehydrogenase | Unit: U/L
% --------------------------------------------------
disease(low_glutamate_dehydrogenase, glutamate_dehydrogenase, 0, 8).
disease(high_glutamate_dehydrogenase, glutamate_dehydrogenase, 0, 8).

% --------------------------------------------------
% 223. Glycated Albumin
% Test ID: glycated_albumin | Unit: %
% --------------------------------------------------
disease(low_glycated_albumin, glycated_albumin, 11, 16).
disease(high_glycated_albumin, glycated_albumin, 11, 16).

% --------------------------------------------------
% 224. Growth Hormone Rest
% Test ID: growth_hormone | Unit: ng/mL
% Aliases: growth_hormone_rest
% --------------------------------------------------
disease(high_growth_hormone_rest, growth_hormone, 0, 5).

% --------------------------------------------------
% 225. Haptoglobin
% Test ID: haptoglobin | Unit: mg/dL
% --------------------------------------------------
disease(low_haptoglobin, haptoglobin, 83, 267).
disease(high_haptoglobin, haptoglobin, 83, 267).

% --------------------------------------------------
% 226. Hemoglobin A1c
% Test ID: hba1c | Unit: %
% --------------------------------------------------
disease(low_hba1c, hba1c, 4.0, 5.6).
disease(high_hba1c, hba1c, 4.0, 5.6).

% --------------------------------------------------
% 227. HDL Cholesterol (low is the risk)
% Test ID: hdl_cholesterol | Unit: mg/dL
% Note: upper value is a placeholder (no high-side disease)
% --------------------------------------------------
disease(low_hdl_cholesterol, hdl_cholesterol, 40, 200, male).
disease(low_hdl_cholesterol, hdl_cholesterol, 50, 200, female).

% --------------------------------------------------
% 228. Human Epididymis Protein 4 (HE4)
% Test ID: he4 | Unit: pmol/L
% --------------------------------------------------
disease(low_he4, he4, 0, 140, female).
disease(high_he4, he4, 0, 140, female).

% --------------------------------------------------
% 229. Hematocrit
% Test ID: hematocrit | Unit: %
% --------------------------------------------------
disease(low_hematocrit, hematocrit, 41, 53, male).
disease(low_hematocrit, hematocrit, 36, 46, female).
disease(high_hematocrit, hematocrit, 41, 53, male).
disease(high_hematocrit, hematocrit, 36, 46, female).

% --------------------------------------------------
% 230. Hemoglobin
% Test ID: hemoglobin | Unit: g/dL
% --------------------------------------------------
disease(anemia_indicator, hemoglobin, 13.2, 16.6, male).
disease(anemia_indicator, hemoglobin, 11.6, 15.0, female).
disease(high_hemoglobin_indicator, hemoglobin, 13.2, 16.6, male).
disease(high_hemoglobin_indicator, hemoglobin, 11.6, 15.0, female).

% --------------------------------------------------
% 231. Hemoglobin A
% Test ID: hemoglobin_a | Unit: %
% --------------------------------------------------
disease(low_hemoglobin_a, hemoglobin_a, 96, 98).
disease(high_hemoglobin_a, hemoglobin_a, 96, 98).

% --------------------------------------------------
% 232. Hemoglobin A2
% Test ID: hemoglobin_a2 | Unit: %
% --------------------------------------------------
disease(low_hemoglobin_a2, hemoglobin_a2, 2.2, 3.2).
disease(high_hemoglobin_a2, hemoglobin_a2, 2.2, 3.2).

% --------------------------------------------------
% 233. Hemoglobin F (Fetal Hemoglobin)
% Test ID: hemoglobin_f | Unit: %
% --------------------------------------------------
disease(high_hemoglobin_f, hemoglobin_f, 0, 1.0).

% --------------------------------------------------
% 234. Histamine Urine
% Test ID: histamine_urine | Unit: mcg/24 hr
% --------------------------------------------------
disease(low_histamine_urine, histamine_urine, 20, 50).
disease(high_histamine_urine, histamine_urine, 20, 50).

% --------------------------------------------------
% 235. HOMA-IR
% Test ID: homa_ir | Unit: index
% --------------------------------------------------
disease(low_homa_ir, homa_ir, 0.5, 2.5).
disease(high_homa_ir, homa_ir, 0.5, 2.5).

% --------------------------------------------------
% 236. Homocysteine
% Test ID: homocysteine | Unit: umol/L
% --------------------------------------------------
disease(low_homocysteine, homocysteine, 5, 15).
disease(high_homocysteine, homocysteine, 5, 15).

% --------------------------------------------------
% 237. High-Sensitivity CRP (cardiac risk)
% Test ID: hs_crp | Unit: mg/L
% --------------------------------------------------
disease(high_hs_crp, hs_crp, 0, 3.0).

% --------------------------------------------------
% 238. High-Sensitivity Troponin T
% Test ID: hs_troponin_t | Unit: ng/L
% Aliases: troponin_t_hs
% --------------------------------------------------
disease(high_troponin_t_hs, hs_troponin_t, 0, 15, male).
disease(high_troponin_t_hs, hs_troponin_t, 0, 10, female).

% --------------------------------------------------
% 239. Hyaluronic Acid
% Test ID: hyaluronic_acid | Unit: ng/mL
% --------------------------------------------------
disease(low_hyaluronic_acid, hyaluronic_acid, 0, 75).
disease(high_hyaluronic_acid, hyaluronic_acid, 0, 75).

% --------------------------------------------------
% 240. Immunoglobulin A (IgA)
% Test ID: iga | Unit: mg/dL
% --------------------------------------------------
disease(low_iga, iga, 90, 325).
disease(high_iga, iga, 90, 325).

% --------------------------------------------------
% 241. Immunoglobulin E (IgE)
% Test ID: ige | Unit: IU/mL
% --------------------------------------------------
disease(low_ige, ige, 0, 380).
disease(high_ige, ige, 0, 380).

% --------------------------------------------------
% 242. Insulin-like Growth Factor 1 (IGF-1)
% Test ID: igf1 | Unit: ng/mL
% --------------------------------------------------
disease(low_igf1, igf1, 100, 300).
disease(high_igf1, igf1, 100, 300).

% --------------------------------------------------
% 243. IGF Binding Protein 3 (IGFBP-3)
% Test ID: igfbp3 | Unit: mg/L
% --------------------------------------------------
disease(low_igfbp3, igfbp3, 3.4, 6.9).
disease(high_igfbp3, igfbp3, 3.4, 6.9).

% --------------------------------------------------
% 244. Immunoglobulin G (IgG)
% Test ID: igg | Unit: mg/dL
% --------------------------------------------------
disease(low_igg, igg, 800, 1500).
disease(high_igg, igg, 800, 1500).

% --------------------------------------------------
% 245. Immunoglobulin G4 (IgG4)
% Test ID: igg4 | Unit: mg/dL
% --------------------------------------------------
disease(low_igg4, igg4, 4, 86).
disease(high_igg4, igg4, 4, 86).

% --------------------------------------------------
% 246. Immunoglobulin M (IgM)
% Test ID: igm | Unit: mg/dL
% --------------------------------------------------
disease(low_igm, igm, 45, 150).
disease(high_igm, igm, 45, 150).

% --------------------------------------------------
% 247. Immature Granulocytes
% Test ID: immature_granulocytes | Unit: %
% --------------------------------------------------
disease(low_immature_granulocytes, immature_granulocytes, 0, 1).
disease(high_immature_granulocytes, immature_granulocytes, 0, 1).

% --------------------------------------------------
% 248. Immature Platelet Fraction
% Test ID: immature_platelet_fraction | Unit: % of platelet count
% --------------------------------------------------
disease(low_immature_platelet_fraction, immature_platelet_fraction, 1, 5).
disease(high_immature_platelet_fraction, immature_platelet_fraction, 1, 5).

% --------------------------------------------------
% 249. Immature Reticulocyte Fraction
% Test ID: immature_reticulocyte_fraction | Unit: %
% --------------------------------------------------
disease(low_immature_reticulocyte_fraction, immature_reticulocyte_fraction, 2, 15).
disease(high_immature_reticulocyte_fraction, immature_reticulocyte_fraction, 2, 15).

% --------------------------------------------------
% 250. Immune Complexes
% Test ID: immune_complexes | Unit: mcg/dL
% --------------------------------------------------
disease(high_immune_complexes, immune_complexes, 0, 50).

% --------------------------------------------------
% 251. Indirect Bilirubin (total - direct)
% Test ID: indirect_bilirubin | Unit: mg/dL
% --------------------------------------------------
disease(high_indirect_bili, indirect_bilirubin, 0, 0.8).

% --------------------------------------------------
% 252. International Normalized Ratio (INR)
% Test ID: inr | Unit: ratio
% --------------------------------------------------
disease(low_inr, inr, 0.9, 1.2).
disease(high_inr, inr, 0.9, 1.2).

% --------------------------------------------------
% 253. Interleukin-6
% Test ID: interleukin_6 | Unit: pg/mL
% --------------------------------------------------
disease(low_interleukin_6, interleukin_6, 0, 7).
disease(high_interleukin_6, interleukin_6, 0, 7).

% --------------------------------------------------
% 254. Ionized Calcium
% Test ID: ionized_calcium | Unit: mmol/L
% --------------------------------------------------
disease(low_ionized_calcium, ionized_calcium, 1.12, 1.32).
disease(high_ionized_calcium, ionized_calcium, 1.12, 1.32).

% --------------------------------------------------
% 255. Kappa / Lambda Free Light Chain Ratio
% Test ID: kappa_lambda_ratio | Unit: ratio
% --------------------------------------------------
disease(low_kappa_lambda_ratio, kappa_lambda_ratio, 0.26, 1.65).
disease(high_kappa_lambda_ratio, kappa_lambda_ratio, 0.26, 1.65).

% --------------------------------------------------
% 256. Serum Lactate
% Test ID: lactate | Unit: mmol/L
% --------------------------------------------------
disease(low_lactate, lactate, 0.7, 2.1).
disease(high_lactate, lactate, 0.7, 2.1).

% --------------------------------------------------
% 257. Lactate Dehydrogenase (LDH)
% Test ID: ldh | Unit: U/L
% --------------------------------------------------
disease(low_ldh, ldh, 50, 150).
disease(high_ldh, ldh, 50, 150).

% --------------------------------------------------
% 258. LDL Cholesterol (desirable)
% Test ID: ldl_cholesterol | Unit: mg/dL
% --------------------------------------------------
disease(high_ldl, ldl_cholesterol, 0, 100).

% --------------------------------------------------
% 259. LDL Particle Number
% Test ID: ldl_particle_number | Unit: nmol/L
% --------------------------------------------------
disease(low_ldl_particle_number, ldl_particle_number, 0, 1000).
disease(high_ldl_particle_number, ldl_particle_number, 0, 1000).

% --------------------------------------------------
% 260. Leptin
% Test ID: leptin | Unit: ng/mL
% --------------------------------------------------
disease(low_leptin, leptin, 0.5, 13, male).
disease(low_leptin, leptin, 4, 25, female).
disease(high_leptin, leptin, 0.5, 13, male).
disease(high_leptin, leptin, 4, 25, female).

% --------------------------------------------------
% 261. Levetiracetam
% Test ID: levetiracetam | Unit: mcg/mL
% --------------------------------------------------
disease(low_levetiracetam, levetiracetam, 12, 46).
disease(high_levetiracetam, levetiracetam, 12, 46).

% --------------------------------------------------
% 262. Luteinizing Hormone (LH), males
% Test ID: lh | Unit: IU/L
% --------------------------------------------------
disease(low_lh_male, lh, 1.3, 9.6, male).
disease(high_lh_male, lh, 1.3, 9.6, male).

% --------------------------------------------------
% 263. Lipase, Serum
% Test ID: lipase | Unit: U/L
% --------------------------------------------------
disease(low_lipase, lipase, 13, 60).
disease(high_lipase, lipase, 13, 60).

% --------------------------------------------------
% 264. Lipoprotein(a)
% Test ID: lipoprotein_a | Unit: nmol/L
% --------------------------------------------------
disease(high_lpa, lipoprotein_a, 0, 75).

% --------------------------------------------------
% 265. Lithium
% Test ID: lithium | Unit: mmol/L
% --------------------------------------------------
disease(low_lithium, lithium, 0.6, 1.2).
disease(high_lithium, lithium, 0.6, 1.2).

% --------------------------------------------------
% 266. Liver Stiffness (elastography)
% Test ID: liver_stiffness | Unit: kPa
% --------------------------------------------------
disease(low_liver_stiffness, liver_stiffness, 2, 7).
disease(high_liver_stiffness, liver_stiffness, 2, 7).

% --------------------------------------------------
% 267. Lipoprotein-associated Phospholipase A2 (Lp-PLA2)
% Test ID: lp_pla2 | Unit: ng/mL
% --------------------------------------------------
disease(low_lp_pla2, lp_pla2, 0, 200).
disease(high_lp_pla2, lp_pla2, 0, 200).

% --------------------------------------------------
% 268. Lymphocytes
% Test ID: lymphocytes | Unit: %
% --------------------------------------------------
disease(low_lymphocytes, lymphocytes, 18, 52).
disease(high_lymphocytes, lymphocytes, 18, 52).

% --------------------------------------------------
% 269. Magnesium
% Test ID: magnesium | Unit: mg/dL
% --------------------------------------------------
disease(hypomagnesemia, magnesium, 1.7, 2.2).
disease(hypermagnesemia, magnesium, 1.7, 2.2).

% --------------------------------------------------
% 270. Mean Corpuscular Hemoglobin (MCH)
% Test ID: mch | Unit: pg/cell
% --------------------------------------------------
disease(low_mch, mch, 25, 35).
disease(high_mch, mch, 25, 35).

% --------------------------------------------------
% 271. Mean Corpuscular Hemoglobin Concentration (MCHC)
% Test ID: mchc | Unit: g/dL
% --------------------------------------------------
disease(low_mchc, mchc, 30, 35).
disease(high_mchc, mchc, 30, 35).

% --------------------------------------------------
% 272. Mean Corpuscular Volume (MCV)
% Test ID: mcv | Unit: fL
% --------------------------------------------------
disease(low_mcv, mcv, 80, 100).
disease(high_mcv, mcv, 80, 100).

% --------------------------------------------------
% 273. Mean Arterial Pressure
% Test ID: mean_arterial_pressure | Unit: mmHg
% --------------------------------------------------
disease(low_mean_arterial_pressure, mean_arterial_pressure, 70, 100).
disease(high_mean_arterial_pressure, mean_arterial_pressure, 70, 100).

% --------------------------------------------------
% 274. Mean Platelet Volume
% Test ID: mean_platelet_volume | Unit: fL
% --------------------------------------------------
disease(low_mean_platelet_volume, mean_platelet_volume, 7.5, 12.0).
disease(high_mean_platelet_volume, mean_platelet_volume, 7.5, 12.0).

% --------------------------------------------------
% 275. Methemoglobin, Blood
% Test ID: methemoglobin | Unit: % of total hemoglobin
% --------------------------------------------------
disease(high_methemoglobin, methemoglobin, 0, 1.5).

% --------------------------------------------------
% 276. Methylmalonic Acid, Serum
% Test ID: methylmalonic_acid | Unit: nmol/mL
% --------------------------------------------------
disease(high_methylmalonic_acid, methylmalonic_acid, 0, 0.4).

% --------------------------------------------------
% 277. Mixed Venous Oxygen Saturation
% Test ID: mixed_venous_oxygen_saturation | Unit: %
% --------------------------------------------------
disease(low_mixed_venous_oxygen_saturation, mixed_venous_oxygen_saturation, 60, 80).
disease(high_mixed_venous_oxygen_saturation, mixed_venous_oxygen_saturation, 60, 80).

% --------------------------------------------------
% 278. Monocytes
% Test ID: monocytes | Unit: %
% --------------------------------------------------
disease(low_monocytes, monocytes, 3, 10).
disease(high_monocytes, monocytes, 3, 10).

% --------------------------------------------------
% 279. Cortisol, Serum (morning sample)
% Test ID: morning_cortisol | Unit: mcg/dL
% Aliases: cortisol_am
% --------------------------------------------------
disease(low_cortisol_am, morning_cortisol, 7, 25).
disease(high_cortisol_am, morning_cortisol, 7, 25).

% --------------------------------------------------
% 280. Myeloperoxidase
% Test ID: myeloperoxidase | Unit: pmol/L
% --------------------------------------------------
disease(low_myeloperoxidase, myeloperoxidase, 0, 540).
disease(high_myeloperoxidase, myeloperoxidase, 0, 540).

% --------------------------------------------------
% 281. Myoglobin, Serum
% Test ID: myoglobin | Unit: mcg/L
% --------------------------------------------------
disease(high_myoglobin, myoglobin, 0, 58).

% --------------------------------------------------
% 282. Neuron-Specific Enolase (NSE)
% Test ID: neuron_specific_enolase | Unit: ng/mL
% --------------------------------------------------
disease(low_neuron_specific_enolase, neuron_specific_enolase, 0, 16.3).
disease(high_neuron_specific_enolase, neuron_specific_enolase, 0, 16.3).

% --------------------------------------------------
% 283. Neutrophil to Lymphocyte Ratio
% Test ID: neutrophil_lymphocyte_ratio | Unit: ratio
% --------------------------------------------------
disease(low_neutrophil_lymphocyte_ratio, neutrophil_lymphocyte_ratio, 1, 3).
disease(high_neutrophil_lymphocyte_ratio, neutrophil_lymphocyte_ratio, 1, 3).

% --------------------------------------------------
% 284. Neutrophils
% Test ID: neutrophils | Unit: %
% --------------------------------------------------
disease(low_neutrophils, neutrophils, 46, 78).
disease(high_neutrophils, neutrophils, 46, 78).

% --------------------------------------------------
% 285. Cd56 Count
% Test ID: nk_cells | Unit: cells/uL
% Aliases: cd56_count
% --------------------------------------------------
disease(low_cd56_count, nk_cells, 40, 500).
disease(high_cd56_count, nk_cells, 40, 500).

% --------------------------------------------------
% 286. Non-HDL Cholesterol (desirable)
% Test ID: non_hdl_cholesterol | Unit: mg/dL
% --------------------------------------------------
disease(high_non_hdl_cholesterol, non_hdl_cholesterol, 0, 130).

% --------------------------------------------------
% 287. NT-proBNP (adults under 75)
% Test ID: nt_probnp | Unit: pg/mL
% --------------------------------------------------
disease(high_nt_probnp, nt_probnp, 0, 125).

% --------------------------------------------------
% 288. 2-Hour Glucose (OGTT, 75 g)
% Test ID: ogtt_2h_glucose | Unit: mg/dL
% --------------------------------------------------
disease(high_ogtt_2h_glucose, ogtt_2h_glucose, 0, 140).

% --------------------------------------------------
% 289. 17-Hydroxyprogesterone
% Test ID: oh_progesterone_17 | Unit: ng/dL
% --------------------------------------------------
disease(low_oh_progesterone_17, oh_progesterone_17, 50, 250, male).
disease(low_oh_progesterone_17, oh_progesterone_17, 15, 70, female).
disease(high_oh_progesterone_17, oh_progesterone_17, 50, 250, male).
disease(high_oh_progesterone_17, oh_progesterone_17, 15, 70, female).

% --------------------------------------------------
% 290. Omega-3 Index
% Test ID: omega3_index | Unit: %
% --------------------------------------------------
disease(low_omega3_index, omega3_index, 4, 8).
disease(high_omega3_index, omega3_index, 4, 8).

% --------------------------------------------------
% 291. Osteocalcin
% Test ID: osteocalcin | Unit: ng/mL
% --------------------------------------------------
disease(low_osteocalcin, osteocalcin, 11, 46).
disease(high_osteocalcin, osteocalcin, 11, 46).

% --------------------------------------------------
% 292. Oxygen Saturation (SpO2)
% Test ID: oxygen_saturation | Unit: %
% --------------------------------------------------
disease(low_oxygen_saturation, oxygen_saturation, 95, 100).
disease(high_oxygen_saturation, oxygen_saturation, 95, 100).

% --------------------------------------------------
% 293. P1NP
% Test ID: p1np | Unit: ng/mL
% --------------------------------------------------
disease(low_p1np, p1np, 20, 76).
disease(high_p1np, p1np, 20, 76).

% --------------------------------------------------
% 294. P50 (Hemoglobin Oxygen Affinity)
% Test ID: p50_oxygen | Unit: mmHg
% --------------------------------------------------
disease(low_p50_oxygen, p50_oxygen, 24, 28).
disease(high_p50_oxygen, p50_oxygen, 24, 28).

% --------------------------------------------------
% 295. Arterial Carbon Dioxide (PaCO2)
% Test ID: paco2 | Unit: mmHg
% --------------------------------------------------
disease(low_paco2, paco2, 35, 45).
disease(high_paco2, paco2, 35, 45).

% --------------------------------------------------
% 296. Plasminogen Activator Inhibitor-1 Antigen (PAI-1)
% Test ID: pai1_antigen | Unit: ng/mL
% --------------------------------------------------
disease(low_pai1_antigen, pai1_antigen, 4, 43).
disease(high_pai1_antigen, pai1_antigen, 4, 43).

% --------------------------------------------------
% 297. Arterial Oxygen (PaO2)
% Test ID: pao2 | Unit: mmHg
% --------------------------------------------------
disease(low_pao2, pao2, 80, 100).
disease(high_pao2, pao2, 80, 100).

% --------------------------------------------------
% 298. Pepsinogen I
% Test ID: pepsinogen_i | Unit: mcg/L
% --------------------------------------------------
disease(low_pepsinogen_i, pepsinogen_i, 30, 160).
disease(high_pepsinogen_i, pepsinogen_i, 30, 160).

% --------------------------------------------------
% 299. Pepsinogen II
% Test ID: pepsinogen_ii | Unit: mcg/L
% --------------------------------------------------
disease(low_pepsinogen_ii, pepsinogen_ii, 3, 15).
disease(high_pepsinogen_ii, pepsinogen_ii, 3, 15).

% --------------------------------------------------
% 300. Pepsinogen I/II Ratio
% Test ID: pepsinogen_ratio | Unit: ratio
% --------------------------------------------------
disease(low_pepsinogen_ratio, pepsinogen_ratio, 3, 20).
disease(high_pepsinogen_ratio, pepsinogen_ratio, 3, 20).

% --------------------------------------------------
% 301. Phenobarbital
% Test ID: phenobarbital | Unit: mcg/mL
% --------------------------------------------------
disease(low_phenobarbital, phenobarbital, 15, 40).
disease(high_phenobarbital, phenobarbital, 15, 40).

% --------------------------------------------------
% 302. Phenylalanine, Plasma (age 19+)
% Test ID: phenylalanine | Unit: nmol/mL
% --------------------------------------------------
disease(low_phenylalanine, phenylalanine, 35, 85).
disease(high_phenylalanine, phenylalanine, 35, 85).

% --------------------------------------------------
% 303. Phenytoin
% Test ID: phenytoin | Unit: mcg/mL
% --------------------------------------------------
disease(low_phenytoin, phenytoin, 10, 20).
disease(high_phenytoin, phenytoin, 10, 20).

% --------------------------------------------------
% 304. Phosphate
% Test ID: phosphate | Unit: mg/dL
% --------------------------------------------------
disease(hypophosphatemia, phosphate, 3.0, 4.5).
disease(hyperphosphatemia, phosphate, 3.0, 4.5).

% --------------------------------------------------
% 305. Phospholipids Total
% Test ID: phospholipids_total | Unit: mg/dL
% --------------------------------------------------
disease(low_phospholipids_total, phospholipids_total, 200, 300).
disease(high_phospholipids_total, phospholipids_total, 200, 300).

% --------------------------------------------------
% 306. Plasma Dopamine
% Test ID: plasma_dopamine | Unit: pg/mL
% --------------------------------------------------
disease(high_plasma_dopamine, plasma_dopamine, 0, 30).

% --------------------------------------------------
% 307. Plasma Free Hemoglobin
% Test ID: plasma_free_hemoglobin | Unit: mg/dL
% --------------------------------------------------
disease(low_plasma_free_hemoglobin, plasma_free_hemoglobin, 0, 5).
disease(high_plasma_free_hemoglobin, plasma_free_hemoglobin, 0, 5).

% --------------------------------------------------
% 308. Plasma Free Metanephrine
% Test ID: plasma_metanephrine | Unit: nmol/L
% --------------------------------------------------
disease(high_plasma_metanephrine, plasma_metanephrine, 0, 0.5).

% --------------------------------------------------
% 309. Plasma Free Normetanephrine
% Test ID: plasma_normetanephrine | Unit: nmol/L
% --------------------------------------------------
disease(high_plasma_normetanephrine, plasma_normetanephrine, 0, 0.9).

% --------------------------------------------------
% 310. Plasma Renin Activity
% Test ID: plasma_renin_activity | Unit: ng/mL/hr
% --------------------------------------------------
disease(low_plasma_renin_activity, plasma_renin_activity, 0.6, 4.3).
disease(high_plasma_renin_activity, plasma_renin_activity, 0.6, 4.3).

% --------------------------------------------------
% 311. Plasma Viscosity
% Test ID: plasma_viscosity | Unit: mPa.s
% --------------------------------------------------
disease(low_plasma_viscosity, plasma_viscosity, 1.5, 1.72).
disease(high_plasma_viscosity, plasma_viscosity, 1.5, 1.72).

% --------------------------------------------------
% 312. Plasminogen
% Test ID: plasminogen | Unit: %
% --------------------------------------------------
disease(low_plasminogen, plasminogen, 75, 140).
disease(high_plasminogen, plasminogen, 75, 140).

% --------------------------------------------------
% 313. Platelet Closure Time Adp
% Test ID: platelet_closure_time_adp | Unit: seconds
% --------------------------------------------------
disease(low_platelet_closure_time_adp, platelet_closure_time_adp, 58, 123).
disease(high_platelet_closure_time_adp, platelet_closure_time_adp, 58, 123).

% --------------------------------------------------
% 314. Platelet Closure Time Epinephrine
% Test ID: platelet_closure_time_epinephrine | Unit: seconds
% --------------------------------------------------
disease(low_platelet_closure_time_epinephrine, platelet_closure_time_epinephrine, 60, 143).
disease(high_platelet_closure_time_epinephrine, platelet_closure_time_epinephrine, 60, 143).

% --------------------------------------------------
% 315. Platelet Distribution Width
% Test ID: platelet_distribution_width | Unit: fL
% --------------------------------------------------
disease(low_platelet_distribution_width, platelet_distribution_width, 9, 17).
disease(high_platelet_distribution_width, platelet_distribution_width, 9, 17).

% --------------------------------------------------
% 316. Platelet Large Cell Ratio
% Test ID: platelet_large_cell_ratio | Unit: %
% --------------------------------------------------
disease(low_platelet_large_cell_ratio, platelet_large_cell_ratio, 13, 43).
disease(high_platelet_large_cell_ratio, platelet_large_cell_ratio, 13, 43).

% --------------------------------------------------
% 317. Platelet to Lymphocyte Ratio
% Test ID: platelet_lymphocyte_ratio | Unit: ratio
% --------------------------------------------------
disease(low_platelet_lymphocyte_ratio, platelet_lymphocyte_ratio, 50, 150).
disease(high_platelet_lymphocyte_ratio, platelet_lymphocyte_ratio, 50, 150).

% --------------------------------------------------
% 318. Plateletcrit
% Test ID: plateletcrit | Unit: %
% --------------------------------------------------
disease(low_plateletcrit, plateletcrit, 0.19, 0.39).
disease(high_plateletcrit, plateletcrit, 0.19, 0.39).

% --------------------------------------------------
% 319. Platelets
% Test ID: platelets | Unit: cells/uL
% --------------------------------------------------
disease(thrombocytopenia, platelets, 150000, 400000).
disease(thrombocytosis, platelets, 150000, 400000).

% --------------------------------------------------
% 320. Pleural Fluid pH
% Test ID: pleural_fluid_ph | Unit: pH
% --------------------------------------------------
disease(low_pleural_fluid_ph, pleural_fluid_ph, 7.60, 7.64).
disease(high_pleural_fluid_ph, pleural_fluid_ph, 7.60, 7.64).

% --------------------------------------------------
% 321. Porphyrins Total
% Test ID: porphyrins_total | Unit: mcg/dL
% --------------------------------------------------
disease(high_porphyrins_total, porphyrins_total, 0, 1.0).

% --------------------------------------------------
% 322. Potassium
% Test ID: potassium | Unit: mmol/L
% --------------------------------------------------
disease(hypokalemia, potassium, 3.5, 5.0).
disease(hyperkalemia, potassium, 3.5, 5.0).

% --------------------------------------------------
% 323. Prealbumin
% Test ID: prealbumin | Unit: mg/dL
% --------------------------------------------------
disease(low_prealbumin, prealbumin, 15, 36).
disease(high_prealbumin, prealbumin, 15, 36).

% --------------------------------------------------
% 324. Procalcitonin
% Test ID: procalcitonin | Unit: ng/mL
% --------------------------------------------------
disease(high_procalcitonin, procalcitonin, 0, 0.1).

% --------------------------------------------------
% 325. Progesterone
% Test ID: progesterone | Unit: ng/mL
% --------------------------------------------------
disease(low_progesterone, progesterone, 0.2, 1.4, male).
disease(low_progesterone, progesterone, 0.2, 25, female).
disease(high_progesterone, progesterone, 0.2, 1.4, male).
disease(high_progesterone, progesterone, 0.2, 25, female).

% --------------------------------------------------
% 326. Proinsulin
% Test ID: proinsulin | Unit: pmol/L
% --------------------------------------------------
disease(low_proinsulin, proinsulin, 0, 10).
disease(high_proinsulin, proinsulin, 0, 10).

% --------------------------------------------------
% 327. Prolactin, Serum
% Test ID: prolactin | Unit: ng/mL
% --------------------------------------------------
disease(low_prolactin, prolactin, 4.0, 15.2, male).
disease(low_prolactin, prolactin, 4.8, 23.3, female).
disease(high_prolactin, prolactin, 4.0, 15.2, male).
disease(high_prolactin, prolactin, 4.8, 23.3, female).

% --------------------------------------------------
% 328. Protein C Activity
% Test ID: protein_c | Unit: %
% --------------------------------------------------
disease(low_protein_c, protein_c, 65, 150).
disease(high_protein_c, protein_c, 65, 150).

% --------------------------------------------------
% 329. Protein S Activity
% Test ID: protein_s | Unit: %
% --------------------------------------------------
disease(low_protein_s, protein_s, 57, 131).
disease(high_protein_s, protein_s, 57, 131).

% --------------------------------------------------
% 330. Prostate-Specific Antigen (PSA), total
% Test ID: psa | Unit: ng/mL
% Aliases: psa_total
% --------------------------------------------------
disease(high_psa, psa, 0, 4.0, male).

% --------------------------------------------------
% 331. Prothrombin Time (PT)
% Test ID: pt | Unit: seconds
% --------------------------------------------------
disease(low_pt, pt, 11, 14).
disease(high_pt, pt, 11, 14).

% --------------------------------------------------
% 332. Parathyroid Hormone (PTH), intact
% Test ID: pth | Unit: pg/mL
% --------------------------------------------------
disease(low_pth, pth, 10, 65).
disease(high_pth, pth, 10, 65).

% --------------------------------------------------
% 333. Parathyroid Hormone-Related Peptide
% Test ID: pthrp | Unit: pmol/L
% --------------------------------------------------
disease(high_pthrp, pthrp, 0, 4.2).

% --------------------------------------------------
% 334. Pyruvate, Blood
% Test ID: pyruvate | Unit: mmol/L
% --------------------------------------------------
disease(low_pyruvate, pyruvate, 0.08, 0.16).
disease(high_pyruvate, pyruvate, 0.08, 0.16).

% --------------------------------------------------
% 335. Random Glucose, Serum
% Test ID: random_glucose | Unit: mg/dL
% --------------------------------------------------
disease(low_random_glucose, random_glucose, 70, 140).
disease(high_random_glucose, random_glucose, 70, 140).

% --------------------------------------------------
% 336. Red Blood Cells (RBC)
% Test ID: rbc | Unit: million cells/uL
% --------------------------------------------------
disease(low_rbc_count, rbc, 4.35, 5.65, male).
disease(low_rbc_count, rbc, 3.92, 5.13, female).
disease(high_rbc_count, rbc, 4.35, 5.65, male).
disease(high_rbc_count, rbc, 3.92, 5.13, female).

% --------------------------------------------------
% 337. Red Cell Folate
% Test ID: rbc_folate | Unit: ng/mL
% --------------------------------------------------
disease(low_rbc_folate, rbc_folate, 280, 791).
disease(high_rbc_folate, rbc_folate, 280, 791).

% --------------------------------------------------
% 338. Red Cell Distribution Width (RDW)
% Test ID: rdw | Unit: %
% --------------------------------------------------
disease(low_rdw, rdw, 11.5, 14.5).
disease(high_rdw, rdw, 11.5, 14.5).

% --------------------------------------------------
% 339. Red Cell Distribution Width - Standard Deviation (RDW-SD)
% Test ID: rdw_sd | Unit: fL
% --------------------------------------------------
disease(low_rdw_sd, rdw_sd, 39, 46).
disease(high_rdw_sd, rdw_sd, 39, 46).

% --------------------------------------------------
% 340. Reptilase Time
% Test ID: reptilase_time | Unit: seconds
% --------------------------------------------------
disease(low_reptilase_time, reptilase_time, 14, 22).
disease(high_reptilase_time, reptilase_time, 14, 22).

% --------------------------------------------------
% 341. Respiratory Rate
% Test ID: respiratory_rate | Unit: breaths/min
% --------------------------------------------------
disease(low_respiratory_rate, respiratory_rate, 12, 20).
disease(high_respiratory_rate, respiratory_rate, 12, 20).

% --------------------------------------------------
% 342. Resting Heart Rate
% Test ID: resting_heart_rate | Unit: beats/min
% --------------------------------------------------
disease(low_resting_heart_rate, resting_heart_rate, 60, 100).
disease(high_resting_heart_rate, resting_heart_rate, 60, 100).

% --------------------------------------------------
% 343. Reticulocyte Absolute Count
% Test ID: reticulocyte_absolute_count | Unit: cells/uL
% --------------------------------------------------
disease(low_reticulocyte_absolute_count, reticulocyte_absolute_count, 25000, 75000).
disease(high_reticulocyte_absolute_count, reticulocyte_absolute_count, 25000, 75000).

% --------------------------------------------------
% 344. Reticulocyte Hemoglobin
% Test ID: reticulocyte_hemoglobin | Unit: pg
% --------------------------------------------------
disease(low_reticulocyte_hemoglobin, reticulocyte_hemoglobin, 28, 35).
disease(high_reticulocyte_hemoglobin, reticulocyte_hemoglobin, 28, 35).

% --------------------------------------------------
% 345. Reticulocyte Percentage
% Test ID: reticulocytes | Unit: %
% --------------------------------------------------
disease(low_reticulocytes, reticulocytes, 0.5, 1.5).
disease(high_reticulocytes, reticulocytes, 0.5, 1.5).

% --------------------------------------------------
% 346. Retinol Binding Protein
% Test ID: retinol_binding_protein | Unit: mg/dL
% --------------------------------------------------
disease(low_retinol_binding_protein, retinol_binding_protein, 3, 6).
disease(high_retinol_binding_protein, retinol_binding_protein, 3, 6).

% --------------------------------------------------
% 347. Reverse T3
% Test ID: reverse_t3 | Unit: ng/dL
% --------------------------------------------------
disease(low_reverse_t3, reverse_t3, 10, 24).
disease(high_reverse_t3, reverse_t3, 10, 24).

% --------------------------------------------------
% 348. Rheumatoid Factor
% Test ID: rheumatoid_factor | Unit: IU/mL
% --------------------------------------------------
disease(high_rf, rheumatoid_factor, 0, 15).

% --------------------------------------------------
% 349. Riboflavin (Vitamin B2)
% Test ID: riboflavin_b2 | Unit: mcg/dL
% --------------------------------------------------
disease(low_riboflavin_b2, riboflavin_b2, 4, 24).
disease(high_riboflavin_b2, riboflavin_b2, 4, 24).

% --------------------------------------------------
% 350. S100B Protein
% Test ID: s100b | Unit: mcg/L
% --------------------------------------------------
disease(low_s100b, s100b, 0, 0.15).
disease(high_s100b, s100b, 0, 0.15).

% --------------------------------------------------
% 351. Salicylate
% Test ID: salicylate | Unit: mg/dL
% --------------------------------------------------
disease(low_salicylate, salicylate, 0, 10).
disease(high_salicylate, salicylate, 0, 10).

% --------------------------------------------------
% 352. Salivary Cortisol Midnight
% Test ID: salivary_cortisol_midnight | Unit: mcg/dL
% --------------------------------------------------
disease(high_salivary_cortisol_midnight, salivary_cortisol_midnight, 0, 0.09).

% --------------------------------------------------
% 353. Squamous Cell Carcinoma Antigen (SCC)
% Test ID: scc_antigen | Unit: ng/mL
% --------------------------------------------------
disease(low_scc_antigen, scc_antigen, 0, 1.5).
disease(high_scc_antigen, scc_antigen, 0, 1.5).

% --------------------------------------------------
% 354. Selenium, Serum
% Test ID: selenium | Unit: mcg/L
% --------------------------------------------------
disease(low_selenium, selenium, 110, 165).
disease(high_selenium, selenium, 110, 165).

% --------------------------------------------------
% 355. Serum Amyloid A
% Test ID: serum_amyloid_a | Unit: mg/L
% --------------------------------------------------
disease(low_serum_amyloid_a, serum_amyloid_a, 0, 6.4).
disease(high_serum_amyloid_a, serum_amyloid_a, 0, 6.4).

% --------------------------------------------------
% 356. Serum Bile Acids
% Test ID: serum_bile_acids | Unit: umol/L
% --------------------------------------------------
disease(low_serum_bile_acids, serum_bile_acids, 0, 10).
disease(high_serum_bile_acids, serum_bile_acids, 0, 10).

% --------------------------------------------------
% 357. Chromium, Serum
% Test ID: serum_chromium | Unit: ng/mL
% --------------------------------------------------
disease(high_chromium, serum_chromium, 0, 0.4).

% --------------------------------------------------
% 358. Serum Copper
% Test ID: serum_copper | Unit: mcg/dL
% --------------------------------------------------
disease(low_serum_copper, serum_copper, 100, 200).
disease(high_serum_copper, serum_copper, 100, 200).

% --------------------------------------------------
% 359. Serum Cystatin C
% Test ID: serum_cystatin_c | Unit: mg/L
% --------------------------------------------------
disease(low_serum_cystatin_c, serum_cystatin_c, 0.6, 1.0).
disease(high_serum_cystatin_c, serum_cystatin_c, 0.6, 1.0).

% --------------------------------------------------
% 360. Folate, Serum (deficiency only)
% Test ID: serum_folate | Unit: ng/mL
% Aliases: folate
% Note: upper value is a placeholder (no high-side disease)
% --------------------------------------------------
disease(low_folate, serum_folate, 4.0, 100).

% --------------------------------------------------
% 361. Serum Iron
% Test ID: serum_iron | Unit: mcg/dL
% --------------------------------------------------
disease(low_serum_iron, serum_iron, 65, 180, male).
disease(low_serum_iron, serum_iron, 30, 170, female).
disease(high_serum_iron, serum_iron, 65, 180, male).
disease(high_serum_iron, serum_iron, 30, 170, female).

% --------------------------------------------------
% 362. Serum Osmolality
% Test ID: serum_osmolality | Unit: mOsm/kg H2O
% --------------------------------------------------
disease(low_serum_osmolality, serum_osmolality, 275, 295).
disease(high_serum_osmolality, serum_osmolality, 275, 295).

% --------------------------------------------------
% 363. Sex Hormone-Binding Globulin (SHBG)
% Test ID: shbg | Unit: nmol/L
% --------------------------------------------------
disease(low_shbg, shbg, 10, 57, male).
disease(low_shbg, shbg, 18, 144, female).
disease(high_shbg, shbg, 10, 57, male).
disease(high_shbg, shbg, 18, 144, female).

% --------------------------------------------------
% 364. Sodium
% Test ID: sodium | Unit: mmol/L
% --------------------------------------------------
disease(hyponatremia, sodium, 135, 145).
disease(hypernatremia, sodium, 135, 145).

% --------------------------------------------------
% 365. Soluble IL-2 Receptor
% Test ID: soluble_il2_receptor | Unit: U/mL
% --------------------------------------------------
disease(low_soluble_il2_receptor, soluble_il2_receptor, 223, 710).
disease(high_soluble_il2_receptor, soluble_il2_receptor, 223, 710).

% --------------------------------------------------
% 366. Soluble ST2
% Test ID: soluble_st2 | Unit: ng/mL
% --------------------------------------------------
disease(low_soluble_st2, soluble_st2, 0, 35).
disease(high_soluble_st2, soluble_st2, 0, 35).

% --------------------------------------------------
% 367. Soluble Transferrin Receptor
% Test ID: soluble_transferrin_receptor | Unit: mg/L
% --------------------------------------------------
disease(low_soluble_transferrin_receptor, soluble_transferrin_receptor, 2.2, 5.0).
disease(high_soluble_transferrin_receptor, soluble_transferrin_receptor, 2.2, 5.0).

% --------------------------------------------------
% 368. Sperm Density
% Test ID: sperm_density | Unit: million/mL
% --------------------------------------------------
disease(low_sperm_density, sperm_density, 10, 150).
disease(high_sperm_density, sperm_density, 10, 150).

% --------------------------------------------------
% 369. Synovial Fluid White Blood Cells
% Test ID: synovial_wbc | Unit: cells/uL
% --------------------------------------------------
disease(low_synovial_wbc, synovial_wbc, 0, 200).
disease(high_synovial_wbc, synovial_wbc, 0, 200).

% --------------------------------------------------
% 370. Systolic Blood Pressure
% Test ID: systolic_blood_pressure | Unit: mmHg
% --------------------------------------------------
disease(low_systolic_blood_pressure, systolic_blood_pressure, 90, 120).
disease(high_systolic_blood_pressure, systolic_blood_pressure, 90, 120).

% --------------------------------------------------
% 371. Total Triiodothyronine (T3)
% Test ID: t3 | Unit: ng/dL
% --------------------------------------------------
disease(low_t3, t3, 100, 200).
disease(high_t3, t3, 100, 200).

% --------------------------------------------------
% 372. T3 Resin Uptake
% Test ID: t3_resin_uptake | Unit: %
% --------------------------------------------------
disease(low_t3_resin_uptake, t3_resin_uptake, 25, 35).
disease(high_t3_resin_uptake, t3_resin_uptake, 25, 35).

% --------------------------------------------------
% 373. Total Thyroxine (T4)
% Test ID: t4 | Unit: mcg/dL
% --------------------------------------------------
disease(low_t4, t4, 5, 12).
disease(high_t4, t4, 5, 12).

% --------------------------------------------------
% 374. Tacrolimus
% Test ID: tacrolimus | Unit: ng/mL
% --------------------------------------------------
disease(low_tacrolimus, tacrolimus, 5, 15).
disease(high_tacrolimus, tacrolimus, 5, 15).

% --------------------------------------------------
% 375. Total Testosterone, Serum
% Test ID: testosterone_total | Unit: ng/dL
% --------------------------------------------------
disease(low_testosterone_total, testosterone_total, 240, 950, male).
disease(low_testosterone_total, testosterone_total, 8, 60, female).
disease(high_testosterone_total, testosterone_total, 240, 950, male).
disease(high_testosterone_total, testosterone_total, 8, 60, female).

% --------------------------------------------------
% 376. Theophylline
% Test ID: theophylline | Unit: mcg/mL
% --------------------------------------------------
disease(low_theophylline, theophylline, 10, 20).
disease(high_theophylline, theophylline, 10, 20).

% --------------------------------------------------
% 377. Thiamine (Vitamin B1), Whole Blood
% Test ID: thiamine | Unit: nmol/L
% --------------------------------------------------
disease(low_thiamine, thiamine, 70, 180).
disease(high_thiamine, thiamine, 70, 180).

% --------------------------------------------------
% 378. Thrombin Time
% Test ID: thrombin_time | Unit: seconds
% --------------------------------------------------
disease(low_thrombin_time, thrombin_time, 14, 19).
disease(high_thrombin_time, thrombin_time, 14, 19).

% --------------------------------------------------
% 379. Thyroglobulin, Tumor Marker
% Test ID: thyroglobulin | Unit: ng/mL
% --------------------------------------------------
disease(high_thyroglobulin, thyroglobulin, 0, 33).

% --------------------------------------------------
% 380. Thyroid Stimulating Immunoglobulin
% Test ID: thyroid_stimulating_immunoglobulin | Unit: index
% --------------------------------------------------
disease(low_thyroid_stimulating_immunoglobulin, thyroid_stimulating_immunoglobulin, 0, 1.3).
disease(high_thyroid_stimulating_immunoglobulin, thyroid_stimulating_immunoglobulin, 0, 1.3).

% --------------------------------------------------
% 381. Thyroxine Binding Globulin
% Test ID: thyroxine_binding_globulin | Unit: mcg/mL
% --------------------------------------------------
disease(low_thyroxine_binding_globulin, thyroxine_binding_globulin, 12, 27).
disease(high_thyroxine_binding_globulin, thyroxine_binding_globulin, 12, 27).

% --------------------------------------------------
% 382. Total Iron Binding Capacity (TIBC)
% Test ID: tibc | Unit: umol/L
% --------------------------------------------------
disease(low_tibc, tibc, 45, 85).
disease(high_tibc, tibc, 45, 85).

% --------------------------------------------------
% 383. Tissue Transglutaminase Igg
% Test ID: tissue_transglutaminase_igg | Unit: U/mL
% --------------------------------------------------
disease(high_tissue_transglutaminase_igg, tissue_transglutaminase_igg, 0, 6.0).

% --------------------------------------------------
% 384. Tumor Necrosis Factor Alpha
% Test ID: tnf_alpha | Unit: pg/mL
% --------------------------------------------------
disease(low_tnf_alpha, tnf_alpha, 0, 8.1).
disease(high_tnf_alpha, tnf_alpha, 0, 8.1).

% --------------------------------------------------
% 385. Total Bilirubin
% Test ID: total_bilirubin | Unit: umol/L
% --------------------------------------------------
disease(low_bilirubin, total_bilirubin, 2, 20).
disease(high_bilirubin, total_bilirubin, 2, 20).

% --------------------------------------------------
% 386. Total Carnitine
% Test ID: total_carnitine | Unit: umol/L
% --------------------------------------------------
disease(low_total_carnitine, total_carnitine, 25, 60).
disease(high_total_carnitine, total_carnitine, 25, 60).

% --------------------------------------------------
% 387. Total Cholesterol (desirable)
% Test ID: total_cholesterol | Unit: mg/dL
% --------------------------------------------------
disease(high_total_cholesterol, total_cholesterol, 0, 200).

% --------------------------------------------------
% 388. Total Lung Capacity (percent predicted)
% Test ID: total_lung_capacity_percent | Unit: %
% --------------------------------------------------
disease(low_total_lung_capacity_percent, total_lung_capacity_percent, 80, 120).
disease(high_total_lung_capacity_percent, total_lung_capacity_percent, 80, 120).

% --------------------------------------------------
% 389. Total Protein
% Test ID: total_protein | Unit: g/dL
% --------------------------------------------------
disease(hypoproteinemia, total_protein, 6.3, 7.9).
disease(hyperproteinemia, total_protein, 6.3, 7.9).

% --------------------------------------------------
% 390. Tissue Plasminogen Activator Antigen (tPA)
% Test ID: tpa_antigen | Unit: ng/mL
% --------------------------------------------------
disease(low_tpa_antigen, tpa_antigen, 1, 12).
disease(high_tpa_antigen, tpa_antigen, 1, 12).

% --------------------------------------------------
% 391. Transferrin
% Test ID: transferrin | Unit: mg/dL
% --------------------------------------------------
disease(low_transferrin, transferrin, 200, 350).
disease(high_transferrin, transferrin, 200, 350).

% --------------------------------------------------
% 392. Transferrin Saturation
% Test ID: transferrin_saturation | Unit: %
% --------------------------------------------------
disease(low_transferrin_saturation, transferrin_saturation, 14, 50).
disease(high_transferrin_saturation, transferrin_saturation, 14, 50).

% --------------------------------------------------
% 393. Triglycerides (normal)
% Test ID: triglycerides | Unit: mg/dL
% --------------------------------------------------
disease(high_triglycerides, triglycerides, 0, 150).

% --------------------------------------------------
% 394. Troponin I
% Test ID: troponin_i | Unit: ng/mL
% --------------------------------------------------
disease(low_troponin_i, troponin_i, 0, 0.04).
disease(high_troponin_i, troponin_i, 0, 0.04).

% --------------------------------------------------
% 395. High-Sensitivity Troponin I
% Test ID: troponin_i_hs | Unit: ng/L
% --------------------------------------------------
disease(high_troponin_i_hs, troponin_i_hs, 0, 20, male).
disease(high_troponin_i_hs, troponin_i_hs, 0, 15, female).

% --------------------------------------------------
% 396. Troponin T
% Test ID: troponin_t | Unit: ng/mL
% --------------------------------------------------
disease(high_troponin_t, troponin_t, 0, 0.01).

% --------------------------------------------------
% 397. Tryptase, Serum
% Test ID: tryptase | Unit: ng/mL
% Aliases: serum_tryptase
% --------------------------------------------------
disease(high_tryptase, tryptase, 0, 11.4).

% --------------------------------------------------
% 398. Thyroid Stimulating Hormone (TSH)
% Test ID: tsh | Unit: mIU/L
% --------------------------------------------------
disease(low_tsh_pattern, tsh, 0.5, 5.0).
disease(high_tsh_pattern, tsh, 0.5, 5.0).

% --------------------------------------------------
% 399. tTG IgA (Celiac screening)
% Test ID: ttg_iga | Unit: U/mL
% Aliases: anti_ttg_iga
% --------------------------------------------------
disease(high_ttg_iga, ttg_iga, 0, 4.0).

% --------------------------------------------------
% 400. Urea Clearance Standard
% Test ID: urea_clearance_standard | Unit: mL/min
% --------------------------------------------------
disease(low_urea_clearance_standard, urea_clearance_standard, 40, 60).
disease(high_urea_clearance_standard, urea_clearance_standard, 40, 60).

% --------------------------------------------------
% 401. Uric Acid, Serum
% Test ID: uric_acid | Unit: mg/dL
% --------------------------------------------------
disease(low_uric_acid, uric_acid, 3.7, 8.0, male).
disease(low_uric_acid, uric_acid, 2.7, 6.1, female).
disease(high_uric_acid, uric_acid, 3.7, 8.0, male).
disease(high_uric_acid, uric_acid, 2.7, 6.1, female).

% --------------------------------------------------
% 402. Urine 5-Hydroxyindoleacetic Acid (5-HIAA)
% Test ID: urine_5hiaa | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_5hiaa, urine_5hiaa, 2, 9).
disease(high_urine_5hiaa, urine_5hiaa, 2, 9).

% --------------------------------------------------
% 403. Urine Albumin/Creatinine Ratio
% Test ID: urine_acr | Unit: mg/g
% --------------------------------------------------
disease(low_urine_acr, urine_acr, 0, 30).
disease(high_urine_acr, urine_acr, 0, 30).

% --------------------------------------------------
% 404. Urine Albumin (24-hour)
% Test ID: urine_albumin_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_albumin_24h, urine_albumin_24h, 0, 25).
disease(high_urine_albumin_24h, urine_albumin_24h, 0, 25).

% --------------------------------------------------
% 405. Urine Albumin Concentration
% Test ID: urine_albumin_concentration | Unit: mg/L
% --------------------------------------------------
disease(low_urine_albumin_concentration, urine_albumin_concentration, 0, 20).
disease(high_urine_albumin_concentration, urine_albumin_concentration, 0, 20).

% --------------------------------------------------
% 406. Urine Aldosterone (24-hour)
% Test ID: urine_aldosterone_24h | Unit: mcg/24 hr
% --------------------------------------------------
disease(low_urine_aldosterone_24h, urine_aldosterone_24h, 2, 16).
disease(high_urine_aldosterone_24h, urine_aldosterone_24h, 2, 16).

% --------------------------------------------------
% 407. Urine Arsenic
% Test ID: urine_arsenic | Unit: mcg/L
% --------------------------------------------------
disease(low_urine_arsenic, urine_arsenic, 0, 35).
disease(high_urine_arsenic, urine_arsenic, 0, 35).

% --------------------------------------------------
% 408. Urine Bacteria Count
% Test ID: urine_bacteria_count | Unit: CFU/mL
% --------------------------------------------------
disease(low_urine_bacteria_count, urine_bacteria_count, 0, 10000).
disease(high_urine_bacteria_count, urine_bacteria_count, 0, 10000).

% --------------------------------------------------
% 409. Urine Beta-2 Microglobulin
% Test ID: urine_beta2_microglobulin | Unit: mg/L
% --------------------------------------------------
disease(low_urine_beta2_microglobulin, urine_beta2_microglobulin, 0, 0.3).
disease(high_urine_beta2_microglobulin, urine_beta2_microglobulin, 0, 0.3).

% --------------------------------------------------
% 410. Urine Calcium (24-hour)
% Test ID: urine_calcium_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_calcium_24h, urine_calcium_24h, 0, 300, male).
disease(low_urine_calcium_24h, urine_calcium_24h, 0, 250, female).
disease(high_urine_calcium_24h, urine_calcium_24h, 0, 300, male).
disease(high_urine_calcium_24h, urine_calcium_24h, 0, 250, female).

% --------------------------------------------------
% 411. Urine Calcium/Creatinine Ratio
% Test ID: urine_calcium_creatinine_ratio | Unit: mg/mg
% --------------------------------------------------
disease(low_urine_calcium_creatinine_ratio, urine_calcium_creatinine_ratio, 0, 0.2).
disease(high_urine_calcium_creatinine_ratio, urine_calcium_creatinine_ratio, 0, 0.2).

% --------------------------------------------------
% 412. Urine Chloride 24H
% Test ID: urine_chloride_24h | Unit: mmol/24 hr
% --------------------------------------------------
disease(low_urine_chloride_24h, urine_chloride_24h, 110, 250).
disease(high_urine_chloride_24h, urine_chloride_24h, 110, 250).

% --------------------------------------------------
% 413. Urine Citrate 24H
% Test ID: urine_citrate_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_citrate_24h, urine_citrate_24h, 320, 1200).
disease(high_urine_citrate_24h, urine_citrate_24h, 320, 1200).

% --------------------------------------------------
% 414. Urine Copper (24-hour)
% Test ID: urine_copper_24h | Unit: mcg/24 hr
% --------------------------------------------------
disease(low_urine_copper_24h, urine_copper_24h, 0, 100).
disease(high_urine_copper_24h, urine_copper_24h, 0, 100).

% --------------------------------------------------
% 415. Urine Coproporphyrin 24h
% Test ID: urine_coproporphyrin_24h | Unit: mcg/24 hr
% --------------------------------------------------
disease(low_urine_coproporphyrin_24h, urine_coproporphyrin_24h, 50, 250).
disease(high_urine_coproporphyrin_24h, urine_coproporphyrin_24h, 50, 250).

% --------------------------------------------------
% 416. Urine Creatine 24h
% Test ID: urine_creatine_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(high_urine_creatine_24h, urine_creatine_24h, 0, 40, male).
disease(high_urine_creatine_24h, urine_creatine_24h, 0, 100, female).

% --------------------------------------------------
% 417. Urine Creatinine (24-hour)
% Test ID: urine_creatinine_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_creatinine_24h, urine_creatinine_24h, 930, 2955, male).
disease(low_urine_creatinine_24h, urine_creatinine_24h, 603, 1783, female).
disease(high_urine_creatinine_24h, urine_creatinine_24h, 930, 2955, male).
disease(high_urine_creatinine_24h, urine_creatinine_24h, 603, 1783, female).

% --------------------------------------------------
% 418. Urine Creatinine Spot
% Test ID: urine_creatinine_spot | Unit: mg/dL
% --------------------------------------------------
disease(low_urine_creatinine_spot, urine_creatinine_spot, 20, 320).
disease(high_urine_creatinine_spot, urine_creatinine_spot, 20, 320).

% --------------------------------------------------
% 419. Urine Cystine 24H
% Test ID: urine_cystine_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_cystine_24h, urine_cystine_24h, 6.7, 27.6).
disease(high_urine_cystine_24h, urine_cystine_24h, 6.7, 27.6).

% --------------------------------------------------
% 420. Urine Delta-Aminolevulinic Acid
% Test ID: urine_delta_ala | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_delta_ala, urine_delta_ala, 0, 7).
disease(high_urine_delta_ala, urine_delta_ala, 0, 7).

% --------------------------------------------------
% 421. Urine Dopamine (24-hour)
% Test ID: urine_dopamine_24h | Unit: mcg/24 hr
% --------------------------------------------------
disease(low_urine_dopamine_24h, urine_dopamine_24h, 65, 400).
disease(high_urine_dopamine_24h, urine_dopamine_24h, 65, 400).

% --------------------------------------------------
% 422. Urine Epinephrine (24-hour)
% Test ID: urine_epinephrine_24h | Unit: mcg/24 hr
% --------------------------------------------------
disease(low_urine_epinephrine_24h, urine_epinephrine_24h, 0, 20).
disease(high_urine_epinephrine_24h, urine_epinephrine_24h, 0, 20).

% --------------------------------------------------
% 423. Urine Epithelial Cells
% Test ID: urine_epithelial_cells | Unit: cells/HPF
% --------------------------------------------------
disease(low_urine_epithelial_cells, urine_epithelial_cells, 0, 5).
disease(high_urine_epithelial_cells, urine_epithelial_cells, 0, 5).

% --------------------------------------------------
% 424. Urine Free Cortisol (24-hour)
% Test ID: urine_free_cortisol | Unit: mcg/24 hr
% --------------------------------------------------
disease(low_urine_free_cortisol, urine_free_cortisol, 4, 50).
disease(high_urine_free_cortisol, urine_free_cortisol, 4, 50).

% --------------------------------------------------
% 425. Urine Glucose Quantitative
% Test ID: urine_glucose_quantitative | Unit: mg/dL
% --------------------------------------------------
disease(low_urine_glucose_quantitative, urine_glucose_quantitative, 0, 15).
disease(high_urine_glucose_quantitative, urine_glucose_quantitative, 0, 15).

% --------------------------------------------------
% 426. Urine Hva 24H
% Test ID: urine_hva_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_hva_24h, urine_hva_24h, 0, 8).
disease(high_urine_hva_24h, urine_hva_24h, 0, 8).

% --------------------------------------------------
% 427. Urine 17-Hydroxycorticosteroids
% Test ID: urine_hydroxycorticosteroids_17 | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_hydroxycorticosteroids_17, urine_hydroxycorticosteroids_17, 3, 10, male).
disease(low_urine_hydroxycorticosteroids_17, urine_hydroxycorticosteroids_17, 2, 8, female).
disease(high_urine_hydroxycorticosteroids_17, urine_hydroxycorticosteroids_17, 3, 10, male).
disease(high_urine_hydroxycorticosteroids_17, urine_hydroxycorticosteroids_17, 2, 8, female).

% --------------------------------------------------
% 428. Urine Iodine
% Test ID: urine_iodine | Unit: mcg/L
% --------------------------------------------------
disease(low_urine_iodine, urine_iodine, 100, 300).
disease(high_urine_iodine, urine_iodine, 100, 300).

% --------------------------------------------------
% 429. Urine Ketones Quantitative
% Test ID: urine_ketones_quantitative | Unit: mg/dL
% --------------------------------------------------
disease(low_urine_ketones_quantitative, urine_ketones_quantitative, 0, 5).
disease(high_urine_ketones_quantitative, urine_ketones_quantitative, 0, 5).

% --------------------------------------------------
% 430. Urine 17-Ketosteroids
% Test ID: urine_ketosteroids_17 | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_ketosteroids_17, urine_ketosteroids_17, 8, 25, male).
disease(low_urine_ketosteroids_17, urine_ketosteroids_17, 5, 15, female).
disease(high_urine_ketosteroids_17, urine_ketosteroids_17, 8, 25, male).
disease(high_urine_ketosteroids_17, urine_ketosteroids_17, 5, 15, female).

% --------------------------------------------------
% 431. Urine Magnesium (24-hour)
% Test ID: urine_magnesium_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_magnesium_24h, urine_magnesium_24h, 14, 290).
disease(high_urine_magnesium_24h, urine_magnesium_24h, 14, 290).

% --------------------------------------------------
% 432. Urine Metanephrine 24h
% Test ID: urine_metanephrine_24h | Unit: mcg/24 hr
% --------------------------------------------------
disease(high_urine_metanephrine_24h, urine_metanephrine_24h, 0, 400).

% --------------------------------------------------
% 433. Urine NGAL
% Test ID: urine_ngal | Unit: ng/mL
% --------------------------------------------------
disease(low_urine_ngal, urine_ngal, 0, 150).
disease(high_urine_ngal, urine_ngal, 0, 150).

% --------------------------------------------------
% 434. Urine Norepinephrine (24-hour)
% Test ID: urine_norepinephrine_24h | Unit: mcg/24 hr
% --------------------------------------------------
disease(low_urine_norepinephrine_24h, urine_norepinephrine_24h, 0, 100).
disease(high_urine_norepinephrine_24h, urine_norepinephrine_24h, 0, 100).

% --------------------------------------------------
% 435. Urine Normetanephrine 24h
% Test ID: urine_normetanephrine_24h | Unit: mcg/24 hr
% --------------------------------------------------
disease(high_urine_normetanephrine_24h, urine_normetanephrine_24h, 0, 900).

% --------------------------------------------------
% 436. Urine NTx
% Test ID: urine_ntx | Unit: nmol BCE/mmol creatinine
% --------------------------------------------------
disease(low_urine_ntx, urine_ntx, 5, 65).
disease(high_urine_ntx, urine_ntx, 5, 65).

% --------------------------------------------------
% 437. Urine Osmolality
% Test ID: urine_osmolality | Unit: mOsm/kg H2O
% --------------------------------------------------
disease(low_urine_osmolality, urine_osmolality, 38, 1400).
disease(high_urine_osmolality, urine_osmolality, 38, 1400).

% --------------------------------------------------
% 438. Urine Oxalate (24-hour)
% Test ID: urine_oxalate_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_oxalate_24h, urine_oxalate_24h, 9.7, 40.5).
disease(high_urine_oxalate_24h, urine_oxalate_24h, 9.7, 40.5).

% --------------------------------------------------
% 439. Urine pH
% Test ID: urine_ph | Unit: pH
% --------------------------------------------------
disease(low_urine_ph, urine_ph, 4.5, 8.0).
disease(high_urine_ph, urine_ph, 4.5, 8.0).

% --------------------------------------------------
% 440. Urine Phosphorus (24-hour)
% Test ID: urine_phosphorus_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_phosphorus_24h, urine_phosphorus_24h, 500, 1200).
disease(high_urine_phosphorus_24h, urine_phosphorus_24h, 500, 1200).

% --------------------------------------------------
% 441. Urine Porphobilinogen
% Test ID: urine_porphobilinogen | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_porphobilinogen, urine_porphobilinogen, 0, 2).
disease(high_urine_porphobilinogen, urine_porphobilinogen, 0, 2).

% --------------------------------------------------
% 442. Urine Potassium (24-hour)
% Test ID: urine_potassium_24h | Unit: mmol/24 hr
% --------------------------------------------------
disease(low_urine_potassium_24h, urine_potassium_24h, 16, 105).
disease(high_urine_potassium_24h, urine_potassium_24h, 16, 105).

% --------------------------------------------------
% 443. Urine Pregnanetriol 24h
% Test ID: urine_pregnanetriol_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_pregnanetriol_24h, urine_pregnanetriol_24h, 0.2, 3.5).
disease(high_urine_pregnanetriol_24h, urine_pregnanetriol_24h, 0.2, 3.5).

% --------------------------------------------------
% 444. Urine Total Protein (24-hour)
% Test ID: urine_protein_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_protein_24h, urine_protein_24h, 0, 100).
disease(high_urine_protein_24h, urine_protein_24h, 0, 100).

% --------------------------------------------------
% 445. Urine Protein Concentration
% Test ID: urine_protein_concentration | Unit: mg/dL
% --------------------------------------------------
disease(low_urine_protein_concentration, urine_protein_concentration, 0, 14).
disease(high_urine_protein_concentration, urine_protein_concentration, 0, 14).

% --------------------------------------------------
% 446. Urine Protein / Creatinine Ratio
% Test ID: urine_protein_creatinine_ratio | Unit: g/g
% --------------------------------------------------
disease(high_urine_pcr, urine_protein_creatinine_ratio, 0, 0.2).

% --------------------------------------------------
% 447. Urine Red Blood Cells
% Test ID: urine_rbc | Unit: cells/HPF
% --------------------------------------------------
disease(low_urine_rbc, urine_rbc, 0, 5).
disease(high_urine_rbc, urine_rbc, 0, 5).

% --------------------------------------------------
% 448. Urine Sodium (24-hour)
% Test ID: urine_sodium_24h | Unit: mmol/24 hr
% --------------------------------------------------
disease(low_urine_sodium_24h, urine_sodium_24h, 22, 328).
disease(high_urine_sodium_24h, urine_sodium_24h, 22, 328).

% --------------------------------------------------
% 449. Urine Specific Gravity
% Test ID: urine_specific_gravity | Unit: ratio
% --------------------------------------------------
disease(low_urine_specific_gravity, urine_specific_gravity, 1.002, 1.030).
disease(high_urine_specific_gravity, urine_specific_gravity, 1.002, 1.030).

% --------------------------------------------------
% 450. Urine Sulfate 24H
% Test ID: urine_sulfate_24h | Unit: mmol/24 hr
% --------------------------------------------------
disease(low_urine_sulfate_24h, urine_sulfate_24h, 20, 80).
disease(high_urine_sulfate_24h, urine_sulfate_24h, 20, 80).

% --------------------------------------------------
% 451. Urine Total Metanephrines
% Test ID: urine_total_metanephrines | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_total_metanephrines, urine_total_metanephrines, 0, 1.0).
disease(high_urine_total_metanephrines, urine_total_metanephrines, 0, 1.0).

% --------------------------------------------------
% 452. Urine Urea (24-hour)
% Test ID: urine_urea_24h | Unit: g/24 hr
% --------------------------------------------------
disease(low_urine_urea_24h, urine_urea_24h, 12, 20).
disease(high_urine_urea_24h, urine_urea_24h, 12, 20).

% --------------------------------------------------
% 453. Urine Urea Nitrogen 24h
% Test ID: urine_urea_nitrogen_24h | Unit: g/24 hr
% --------------------------------------------------
disease(low_urine_urea_nitrogen_24h, urine_urea_nitrogen_24h, 12, 20).
disease(high_urine_urea_nitrogen_24h, urine_urea_nitrogen_24h, 12, 20).

% --------------------------------------------------
% 454. Urine Uric Acid (24-hour)
% Test ID: urine_uric_acid_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_uric_acid_24h, urine_uric_acid_24h, 200, 1000, male).
disease(low_urine_uric_acid_24h, urine_uric_acid_24h, 250, 750, female).
disease(high_urine_uric_acid_24h, urine_uric_acid_24h, 200, 1000, male).
disease(high_urine_uric_acid_24h, urine_uric_acid_24h, 250, 750, female).

% --------------------------------------------------
% 455. Urine Urobilinogen
% Test ID: urine_urobilinogen | Unit: mg/dL
% --------------------------------------------------
disease(low_urine_urobilinogen, urine_urobilinogen, 0.2, 1.0).
disease(high_urine_urobilinogen, urine_urobilinogen, 0.2, 1.0).

% --------------------------------------------------
% 456. Urine Uroporphyrin 24h
% Test ID: urine_uroporphyrin_24h | Unit: mcg/24 hr
% --------------------------------------------------
disease(low_urine_uroporphyrin_24h, urine_uroporphyrin_24h, 10, 30).
disease(high_urine_uroporphyrin_24h, urine_uroporphyrin_24h, 10, 30).

% --------------------------------------------------
% 457. Urine Vma 24H
% Test ID: urine_vma_24h | Unit: mg/24 hr
% --------------------------------------------------
disease(low_urine_vma_24h, urine_vma_24h, 2, 7).
disease(high_urine_vma_24h, urine_vma_24h, 2, 7).

% --------------------------------------------------
% 458. Urine Volume 24H
% Test ID: urine_volume_24h | Unit: mL/24 hr
% --------------------------------------------------
disease(low_urine_volume_24h, urine_volume_24h, 2000, 2500).
disease(high_urine_volume_24h, urine_volume_24h, 2000, 2500).

% --------------------------------------------------
% 459. Urine White Blood Cells
% Test ID: urine_wbc | Unit: cells/HPF
% --------------------------------------------------
disease(low_urine_wbc, urine_wbc, 0, 5).
disease(high_urine_wbc, urine_wbc, 0, 5).

% --------------------------------------------------
% 460. Valproic Acid
% Test ID: valproic_acid | Unit: mcg/mL
% --------------------------------------------------
disease(low_valproic_acid, valproic_acid, 50, 100).
disease(high_valproic_acid, valproic_acid, 50, 100).

% --------------------------------------------------
% 461. Vancomycin Trough
% Test ID: vancomycin_trough | Unit: mcg/mL
% --------------------------------------------------
disease(low_vancomycin_trough, vancomycin_trough, 10, 20).
disease(high_vancomycin_trough, vancomycin_trough, 10, 20).

% --------------------------------------------------
% 462. Venous Pco2
% Test ID: venous_pco2 | Unit: mmHg
% --------------------------------------------------
disease(low_venous_pco2, venous_pco2, 41, 51).
disease(high_venous_pco2, venous_pco2, 41, 51).

% --------------------------------------------------
% 463. Venous Ph
% Test ID: venous_ph | Unit: pH
% --------------------------------------------------
disease(low_venous_ph, venous_ph, 7.31, 7.41).
disease(high_venous_ph, venous_ph, 7.31, 7.41).

% --------------------------------------------------
% 464. Vip
% Test ID: vip | Unit: pg/mL
% --------------------------------------------------
disease(high_vip, vip, 0, 75).

% --------------------------------------------------
% 465. Viscosity Serum
% Test ID: viscosity_serum | Unit: cp
% --------------------------------------------------
disease(low_viscosity_serum, viscosity_serum, 1.4, 1.8).
disease(high_viscosity_serum, viscosity_serum, 1.4, 1.8).

% --------------------------------------------------
% 466. Vitamin A (Retinol), Serum
% Test ID: vitamin_a | Unit: mcg/dL
% --------------------------------------------------
disease(low_vitamin_a, vitamin_a, 32.5, 78.0).
disease(high_vitamin_a, vitamin_a, 32.5, 78.0).

% --------------------------------------------------
% 467. Vitamin B12, Serum
% Test ID: vitamin_b12 | Unit: pg/mL
% --------------------------------------------------
disease(low_vitamin_b12, vitamin_b12, 180, 914).
disease(high_vitamin_b12, vitamin_b12, 180, 914).

% --------------------------------------------------
% 468. Vitamin B6 (Pyridoxal 5-Phosphate)
% Test ID: vitamin_b6 | Unit: mcg/L
% Aliases: vitamin_b6_plp
% --------------------------------------------------
disease(low_vitamin_b6, vitamin_b6, 5, 50).
disease(high_vitamin_b6, vitamin_b6, 5, 50).

% --------------------------------------------------
% 469. Vitamin C (Ascorbic Acid), Plasma
% Test ID: vitamin_c | Unit: mg/dL
% --------------------------------------------------
disease(low_vitamin_c, vitamin_c, 0.4, 2.0).
disease(high_vitamin_c, vitamin_c, 0.4, 2.0).

% --------------------------------------------------
% 470. 25-Hydroxyvitamin D, Serum
% Test ID: vitamin_d_25oh | Unit: ng/mL
% Aliases: vitamin_d
% --------------------------------------------------
disease(low_vitamin_d, vitamin_d_25oh, 20, 50).
disease(high_vitamin_d, vitamin_d_25oh, 20, 50).

% --------------------------------------------------
% 471. Vitamin E (Alpha-Tocopherol), Serum
% Test ID: vitamin_e | Unit: mg/L
% --------------------------------------------------
disease(low_vitamin_e, vitamin_e, 5.5, 17.0).
disease(high_vitamin_e, vitamin_e, 5.5, 17.0).

% --------------------------------------------------
% 472. Vitamin K1, Serum
% Test ID: vitamin_k1 | Unit: ng/mL
% --------------------------------------------------
disease(low_vitamin_k1, vitamin_k1, 0.1, 2.2).
disease(high_vitamin_k1, vitamin_k1, 0.1, 2.2).

% --------------------------------------------------
% 473. Very-Low-Density Lipoprotein Cholesterol (VLDL)
% Test ID: vldl_cholesterol | Unit: mg/dL
% --------------------------------------------------
disease(low_vldl_cholesterol, vldl_cholesterol, 5, 40).
disease(high_vldl_cholesterol, vldl_cholesterol, 5, 40).

% --------------------------------------------------
% 474. Von Willebrand Factor Activity
% Test ID: von_willebrand_factor_activity | Unit: %
% --------------------------------------------------
disease(low_von_willebrand_factor_activity, von_willebrand_factor_activity, 50, 180).
disease(high_von_willebrand_factor_activity, von_willebrand_factor_activity, 50, 180).

% --------------------------------------------------
% 475. Waist Circumference
% Test ID: waist_circumference | Unit: cm
% --------------------------------------------------
disease(low_waist_circumference, waist_circumference, 70, 102, male).
disease(low_waist_circumference, waist_circumference, 60, 88, female).
disease(high_waist_circumference, waist_circumference, 70, 102, male).
disease(high_waist_circumference, waist_circumference, 60, 88, female).

% --------------------------------------------------
% 476. Waist-to-Hip Ratio
% Test ID: waist_hip_ratio | Unit: ratio
% --------------------------------------------------
disease(low_waist_hip_ratio, waist_hip_ratio, 0.80, 0.95, male).
disease(low_waist_hip_ratio, waist_hip_ratio, 0.70, 0.85, female).
disease(high_waist_hip_ratio, waist_hip_ratio, 0.80, 0.95, male).
disease(high_waist_hip_ratio, waist_hip_ratio, 0.70, 0.85, female).

% --------------------------------------------------
% 477. White Blood Cells (WBC)
% Test ID: wbc | Unit: cells/uL
% --------------------------------------------------
disease(leukopenia, wbc, 4000, 10000).
disease(leukocytosis, wbc, 4000, 10000).

% --------------------------------------------------
% 478. Zinc, Serum
% Test ID: zinc | Unit: mcg/dL
% --------------------------------------------------
disease(low_zinc, zinc, 60, 106).
disease(high_zinc, zinc, 60, 106).

% ==================================================
% TEST ALIASES (BACKWARDS COMPATIBILITY)
% Maps legacy/variant test names to canonical Test IDs
% ==================================================

test_alias(alpha2_antiplasmin_activity, alpha2_antiplasmin).
test_alias(anti_myeloperoxidase, anti_mpo).
test_alias(anti_smooth_muscle, anti_smooth_muscle_antibody).
test_alias(anti_ttg_iga, ttg_iga).
test_alias(anticardiolipin_igg, anti_cardiolipin_igg).
test_alias(anticardiolipin_igm, anti_cardiolipin_igm).
test_alias(antimitochondrial_antibodies, anti_mitochondrial_antibody).
test_alias(aso_titer, anti_streptolysin_o).
test_alias(beta2_glycoprotein_igg, anti_beta2_glycoprotein_igg).
test_alias(carcinoembryonic_antigen, cea).
test_alias(cd19_count, cd19_b_cells).
test_alias(cd3_count, cd3_t_cells).
test_alias(cd56_count, nk_cells).
test_alias(cortisol_4pm, evening_cortisol).
test_alias(cortisol_am, morning_cortisol).
test_alias(factor_xiii_activity, factor_xiii).
test_alias(folate, serum_folate).
test_alias(free_kappa, free_kappa_light_chain).
test_alias(free_lambda, free_lambda_light_chain).
test_alias(g6pd, g6pd_activity).
test_alias(growth_hormone_rest, growth_hormone).
test_alias(insulin, fasting_insulin).
test_alias(nucleotidase_5, five_nucleotidase).
test_alias(plasma_aldosterone, aldosterone).
test_alias(psa_total, psa).
test_alias(serum_ace, ace).
test_alias(serum_tryptase, tryptase).
test_alias(thyroglobulin_antibody, anti_thyroglobulin_ab).
test_alias(tpo_antibodies, anti_tpo_antibody).
test_alias(troponin_t_hs, hs_troponin_t).
test_alias(vitamin_b6_plp, vitamin_b6).
test_alias(vitamin_d, vitamin_d_25oh).

% ==================================================
% DISEASE DIRECTIONS
% ==================================================

disease_direction(low_absolute_basophil_count, low).
disease_direction(high_absolute_basophil_count, high).
disease_direction(low_absolute_eosinophil_count, low).
disease_direction(high_absolute_eosinophil_count, high).
disease_direction(high_absolute_eosinophils, high).
disease_direction(low_absolute_lymphocyte_count, low).
disease_direction(high_absolute_lymphocyte_count, high).
disease_direction(low_absolute_lymphocytes, low).
disease_direction(high_absolute_lymphocytes, high).
disease_direction(low_absolute_monocyte_count, low).
disease_direction(high_absolute_monocyte_count, high).
disease_direction(low_absolute_monocytes, low).
disease_direction(high_absolute_monocytes, high).
disease_direction(low_absolute_neutrophil_count, low).
disease_direction(high_absolute_neutrophil_count, high).
disease_direction(low_absolute_neutrophils, low).
disease_direction(high_absolute_neutrophils, high).
disease_direction(low_ace, low).
disease_direction(high_ace, high).
disease_direction(low_acetaminophen, low).
disease_direction(high_acetaminophen, high).
disease_direction(low_acid_phosphatase_prostatic, low).
disease_direction(high_acid_phosphatase_prostatic, high).
disease_direction(low_acid_phosphatase_total, low).
disease_direction(high_acid_phosphatase_total, high).
disease_direction(low_acth, low).
disease_direction(high_acth, high).
disease_direction(low_adh, low).
disease_direction(high_adh, high).
disease_direction(low_adiponectin, low).
disease_direction(high_adiponectin, high).
disease_direction(low_adma, low).
disease_direction(high_adma, high).
disease_direction(low_afp, low).
disease_direction(high_afp, high).
disease_direction(hypoalbuminemia, low).
disease_direction(high_albumin_indicator, high).
disease_direction(low_albumin_globulin_ratio, low).
disease_direction(high_albumin_globulin_ratio, high).
disease_direction(low_aldolase, low).
disease_direction(high_aldolase, high).
disease_direction(high_aldosterone, high).
disease_direction(low_alp, low).
disease_direction(high_alp, high).
disease_direction(low_alpha1_acid_glycoprotein, low).
disease_direction(high_alpha1_acid_glycoprotein, high).
disease_direction(low_alpha1_antitrypsin, low).
disease_direction(high_alpha1_antitrypsin, high).
disease_direction(low_alpha1_globulin, low).
disease_direction(high_alpha1_globulin, high).
disease_direction(low_alpha2_antiplasmin_activity, low).
disease_direction(high_alpha2_antiplasmin_activity, high).
disease_direction(low_alpha2_globulin, low).
disease_direction(high_alpha2_globulin, high).
disease_direction(low_alpha2_macroglobulin, low).
disease_direction(high_alpha2_macroglobulin, high).
disease_direction(low_alpha_amino_nitrogen_urine, low).
disease_direction(high_alpha_amino_nitrogen_urine, high).
disease_direction(low_alt_indicator, low).
disease_direction(high_alt_indicator, high).
disease_direction(low_alveolar_arterial_gradient, low).
disease_direction(high_alveolar_arterial_gradient, high).
disease_direction(low_amh, low).
disease_direction(high_amh, high).
disease_direction(low_amino_acids_urine_24h, low).
disease_direction(high_amino_acids_urine_24h, high).
disease_direction(low_ammonia, low).
disease_direction(high_ammonia, high).
disease_direction(low_amylase, low).
disease_direction(high_amylase, high).
disease_direction(low_amylase_urine, low).
disease_direction(high_amylase_urine, high).
disease_direction(low_androstenedione, low).
disease_direction(high_androstenedione, high).
disease_direction(low_anhydroglucitol_1_5, low).
disease_direction(high_anhydroglucitol_1_5, high).
disease_direction(low_anion_gap, low).
disease_direction(high_anion_gap, high).
disease_direction(high_beta2_glycoprotein_igg, high).
disease_direction(high_anticardiolipin_igg, high).
disease_direction(high_anticardiolipin_igm, high).
disease_direction(high_anti_ccp, high).
disease_direction(low_anti_dnase_b, low).
disease_direction(high_anti_dnase_b, high).
disease_direction(low_anti_dsdna, low).
disease_direction(high_anti_dsdna, high).
disease_direction(high_anti_f_actin, high).
disease_direction(low_anti_gad, low).
disease_direction(high_anti_gad, high).
disease_direction(low_anti_gbm, low).
disease_direction(high_anti_gbm, high).
disease_direction(high_anti_histone, high).
disease_direction(low_anti_jo1, low).
disease_direction(high_anti_jo1, high).
disease_direction(high_anti_lkm, high).
disease_direction(high_anti_mag, high).
disease_direction(high_antimitochondrial_antibodies, high).
disease_direction(high_anti_myeloperoxidase, high).
disease_direction(high_anti_pla2r, high).
disease_direction(low_anti_pr3, low).
disease_direction(high_anti_pr3, high).
disease_direction(high_anti_rnp, high).
disease_direction(low_anti_scl70, low).
disease_direction(high_anti_scl70, high).
disease_direction(low_anti_sm, low).
disease_direction(high_anti_sm, high).
disease_direction(high_anti_smooth_muscle, high).
disease_direction(low_anti_ssa_ro, low).
disease_direction(high_anti_ssa_ro, high).
disease_direction(high_anti_ssa_ssb, high).
disease_direction(low_anti_ssb_la, low).
disease_direction(high_anti_ssb_la, high).
disease_direction(high_aso, high).
disease_direction(high_anti_tg_ab, high).
disease_direction(high_tpo_ab, high).
disease_direction(low_anti_xa_activity, low).
disease_direction(high_anti_xa_activity, high).
disease_direction(high_antinuclear_antibodies, high).
disease_direction(low_antithrombin, low).
disease_direction(high_antithrombin, high).
disease_direction(low_apolipoprotein_a1, low).
disease_direction(high_apolipoprotein_a1, high).
disease_direction(high_apob, high).
disease_direction(low_apolipoprotein_c2, low).
disease_direction(high_apolipoprotein_c2, high).
disease_direction(low_aptt, low).
disease_direction(high_aptt, high).
disease_direction(low_arterial_o2_sat, low).
disease_direction(low_arterial_ph, low).
disease_direction(high_arterial_ph, high).
disease_direction(low_ascitic_wbc, low).
disease_direction(high_ascitic_wbc, high).
disease_direction(low_ast_indicator, low).
disease_direction(high_ast_indicator, high).
disease_direction(low_ast_alt_ratio, low).
disease_direction(high_ast_alt_ratio, high).
disease_direction(low_band_neutrophils, low).
disease_direction(high_band_neutrophils, high).
disease_direction(low_base_excess, low).
disease_direction(high_base_excess, high).
disease_direction(low_basophils, low).
disease_direction(high_basophils, high).
disease_direction(high_beta2_glycoprotein_igm, high).
disease_direction(high_beta2_microglobulin, high).
disease_direction(high_beta_d_glucan, high).
disease_direction(low_beta_globulin, low).
disease_direction(high_beta_globulin, high).
disease_direction(high_hcg, high).
disease_direction(high_beta_hydroxybutyrate, high).
disease_direction(low_bicarbonate, low).
disease_direction(high_bicarbonate, high).
disease_direction(low_bioavailable_testosterone, low).
disease_direction(high_bioavailable_testosterone, high).
disease_direction(low_biotin, low).
disease_direction(high_biotin, high).
disease_direction(low_bleeding_time, low).
disease_direction(high_bleeding_time, high).
disease_direction(low_blood_cadmium, low).
disease_direction(high_blood_cadmium, high).
disease_direction(low_blood_ethanol, low).
disease_direction(high_blood_ethanol, high).
disease_direction(high_lead, high).
disease_direction(low_blood_manganese, low).
disease_direction(high_blood_manganese, high).
disease_direction(low_blood_mercury, low).
disease_direction(high_blood_mercury, high).
disease_direction(low_bnp, low).
disease_direction(high_bnp, high).
disease_direction(low_body_fat_percentage, low).
disease_direction(high_body_fat_percentage, high).
disease_direction(low_body_mass_index, low).
disease_direction(high_body_mass_index, high).
disease_direction(low_body_temperature, low).
disease_direction(high_body_temperature, high).
disease_direction(low_bone_specific_alp, low).
disease_direction(high_bone_specific_alp, high).
disease_direction(low_bun_indicator, low).
disease_direction(high_bun_indicator, high).
disease_direction(low_bun_creatinine_ratio, low).
disease_direction(high_bun_creatinine_ratio, high).
disease_direction(low_c1_esterase_inhibitor_antigen, low).
disease_direction(high_c1_esterase_inhibitor_antigen, high).
disease_direction(low_c1_esterase_inhibitor_function, low).
disease_direction(high_c1_esterase_inhibitor_function, high).
disease_direction(low_c3, low).
disease_direction(high_c3, high).
disease_direction(low_c4, low).
disease_direction(high_c4, high).
disease_direction(low_c_peptide, low).
disease_direction(high_c_peptide, high).
disease_direction(high_ca125, high).
disease_direction(high_ca153, high).
disease_direction(high_ca199, high).
disease_direction(low_ca724, low).
disease_direction(high_ca724, high).
disease_direction(high_ca_27_29, high).
disease_direction(high_calcitonin, high).
disease_direction(low_calcitriol, low).
disease_direction(high_calcitriol, high).
disease_direction(hypocalcemia, low).
disease_direction(hypercalcemia, high).
disease_direction(low_carbamazepine, low).
disease_direction(high_carbamazepine, high).
disease_direction(high_carboxyhemoglobin, high).
disease_direction(low_carotene, low).
disease_direction(high_carotene, high).
disease_direction(low_cd19_count, low).
disease_direction(high_cd19_count, high).
disease_direction(low_cd3_count, low).
disease_direction(high_cd3_count, high).
disease_direction(low_cd4_cd8_ratio, low).
disease_direction(high_cd4_cd8_ratio, high).
disease_direction(low_cd4_count, low).
disease_direction(high_cd4_count, high).
disease_direction(low_cd8_count, low).
disease_direction(high_cd8_count, high).
disease_direction(high_cea, high).
disease_direction(low_ceruloplasmin, low).
disease_direction(high_ceruloplasmin, high).
disease_direction(low_ch50, low).
disease_direction(high_ch50, high).
disease_direction(hypochloremia, low).
disease_direction(hyperchloremia, high).
disease_direction(low_cholinesterase, low).
disease_direction(high_cholinesterase, high).
disease_direction(high_chromogranin_a, high).
disease_direction(low_ck, low).
disease_direction(high_ck, high).
disease_direction(low_ck_mb, low).
disease_direction(high_ck_mb, high).
disease_direction(low_coenzyme_q10, low).
disease_direction(high_coenzyme_q10, high).
disease_direction(high_cold_agglutinin_titer, high).
disease_direction(low_controlled_attenuation_parameter, low).
disease_direction(high_controlled_attenuation_parameter, high).
disease_direction(high_coproporphyrin_blood, high).
disease_direction(high_cortisol_after_1mg_dexamethasone, high).
disease_direction(low_creatinine_indicator, low).
disease_direction(high_creatinine_indicator, high).
disease_direction(low_creatinine_clearance, low).
disease_direction(high_creatinine_clearance, high).
disease_direction(low_crp, low).
disease_direction(high_crp, high).
disease_direction(low_csf_adenosine_deaminase, low).
disease_direction(high_csf_adenosine_deaminase, high).
disease_direction(low_csf_albumin, low).
disease_direction(high_csf_albumin, high).
disease_direction(low_csf_chloride, low).
disease_direction(high_csf_chloride, high).
disease_direction(low_csf_gamma_globulin, low).
disease_direction(high_csf_gamma_globulin, high).
disease_direction(low_csf_glucose, low).
disease_direction(high_csf_glucose, high).
disease_direction(low_csf_igg_index, low).
disease_direction(high_csf_igg_index, high).
disease_direction(low_csf_lactate, low).
disease_direction(high_csf_lactate, high).
disease_direction(high_csf_myelin_basic_protein, high).
disease_direction(low_csf_opening_pressure, low).
disease_direction(high_csf_opening_pressure, high).
disease_direction(low_csf_ph, low).
disease_direction(high_csf_ph, high).
disease_direction(low_csf_protein, low).
disease_direction(high_csf_protein, high).
disease_direction(low_csf_rbc, low).
disease_direction(high_csf_rbc, high).
disease_direction(high_csf_wbc, high).
disease_direction(low_ctx_serum, low).
disease_direction(high_ctx_serum, high).
disease_direction(low_cyclosporine, low).
disease_direction(high_cyclosporine, high).
disease_direction(low_cyfra_21_1, low).
disease_direction(high_cyfra_21_1, high).
disease_direction(low_d_dimer, low).
disease_direction(high_d_dimer, high).
disease_direction(high_delta_aminolevulinic_acid, high).
disease_direction(low_dhea_s, low).
disease_direction(high_dhea_s, high).
disease_direction(low_diastolic_blood_pressure, low).
disease_direction(high_diastolic_blood_pressure, high).
disease_direction(low_digoxin, low).
disease_direction(high_digoxin, high).
disease_direction(low_dihydrotestosterone, low).
disease_direction(high_dihydrotestosterone, high).
disease_direction(low_dilute_russell_viper_venom_time, low).
disease_direction(high_dilute_russell_viper_venom_time, high).
disease_direction(high_direct_bili, high).
disease_direction(low_dlco_percent_predicted, low).
disease_direction(high_dlco_percent_predicted, high).
disease_direction(low_drvvt_ratio, low).
disease_direction(high_drvvt_ratio, high).
disease_direction(low_egfr, low).
disease_direction(low_eosinophil_cationic_protein, low).
disease_direction(high_eosinophil_cationic_protein, high).
disease_direction(low_eosinophils, low).
disease_direction(high_eosinophils, high).
disease_direction(low_erythropoietin, low).
disease_direction(high_erythropoietin, high).
disease_direction(high_esr, high).
disease_direction(low_estradiol, low).
disease_direction(high_estradiol, high).
disease_direction(low_estrone, low).
disease_direction(high_estrone, high).
disease_direction(low_euglobulin_clot_lysis_time, low).
disease_direction(high_euglobulin_clot_lysis_time, high).
disease_direction(high_cortisol_4pm, high).
disease_direction(low_factor_ii, low).
disease_direction(high_factor_ii, high).
disease_direction(low_factor_ix, low).
disease_direction(high_factor_ix, high).
disease_direction(low_factor_v, low).
disease_direction(high_factor_v, high).
disease_direction(low_factor_vii, low).
disease_direction(high_factor_vii, high).
disease_direction(low_factor_viii, low).
disease_direction(high_factor_viii, high).
disease_direction(low_factor_x, low).
disease_direction(high_factor_x, high).
disease_direction(low_factor_xi, low).
disease_direction(high_factor_xi, high).
disease_direction(low_factor_xii, low).
disease_direction(high_factor_xii, high).
disease_direction(low_factor_xiii_activity, low).
disease_direction(high_factor_xiii_activity, high).
disease_direction(low_factor_xiii_b_subunit, low).
disease_direction(high_factor_xiii_b_subunit, high).
disease_direction(hypoglycemia_alert, low).
disease_direction(elevated_fasting_glucose, high).
disease_direction(low_insulin, low).
disease_direction(high_insulin, high).
disease_direction(high_fecal_calprotectin, high).
disease_direction(low_fecal_elastase, low).
disease_direction(high_fecal_elastase, high).
disease_direction(high_fecal_fat_24h, high).
disease_direction(low_fecal_fat_72h, low).
disease_direction(high_fecal_fat_72h, high).
disease_direction(low_fecal_lactoferrin, low).
disease_direction(high_fecal_lactoferrin, high).
disease_direction(low_fecal_ph, low).
disease_direction(high_fecal_ph, high).
disease_direction(high_fecal_weight_24h, high).
disease_direction(low_ferritin_indicator, low).
disease_direction(high_ferritin_indicator, high).
disease_direction(low_fev1_fvc_ratio, low).
disease_direction(high_fev1_fvc_ratio, high).
disease_direction(low_fev1_percent_predicted, low).
disease_direction(high_fev1_percent_predicted, high).
disease_direction(low_fib4_index, low).
disease_direction(high_fib4_index, high).
disease_direction(high_fibrin_degradation_products, high).
disease_direction(low_fibrinogen, low).
disease_direction(high_fibrinogen, high).
disease_direction(high_nucleotidase_5, high).
disease_direction(low_fractional_excretion_sodium, low).
disease_direction(high_fractional_excretion_sodium, high).
disease_direction(low_free_carnitine, low).
disease_direction(high_free_carnitine, high).
disease_direction(low_free_kappa, low).
disease_direction(high_free_kappa, high).
disease_direction(low_free_lambda, low).
disease_direction(high_free_lambda, high).
disease_direction(low_free_t3, low).
disease_direction(high_free_t3, high).
disease_direction(low_free_t4, low).
disease_direction(high_free_t4, high).
disease_direction(low_free_testosterone, low).
disease_direction(high_free_testosterone, high).
disease_direction(low_free_thyroxine_index, low).
disease_direction(high_free_thyroxine_index, high).
disease_direction(low_fructosamine, low).
disease_direction(high_fructosamine, high).
disease_direction(low_fsh_male, low).
disease_direction(high_fsh_male, high).
disease_direction(low_fvc_percent_predicted, low).
disease_direction(high_fvc_percent_predicted, high).
disease_direction(low_g6pd, low).
disease_direction(low_galectin_3, low).
disease_direction(high_galectin_3, high).
disease_direction(low_gamma_globulin, low).
disease_direction(high_gamma_globulin, high).
disease_direction(high_gastrin, high).
disease_direction(low_gentamicin_trough, low).
disease_direction(high_gentamicin_trough, high).
disease_direction(low_ggt, low).
disease_direction(high_ggt, high).
disease_direction(low_globulin, low).
disease_direction(high_globulin, high).
disease_direction(low_glucagon, low).
disease_direction(high_glucagon, high).
disease_direction(low_glutamate_dehydrogenase, low).
disease_direction(high_glutamate_dehydrogenase, high).
disease_direction(low_glycated_albumin, low).
disease_direction(high_glycated_albumin, high).
disease_direction(high_growth_hormone_rest, high).
disease_direction(low_haptoglobin, low).
disease_direction(high_haptoglobin, high).
disease_direction(low_hba1c, low).
disease_direction(high_hba1c, high).
disease_direction(low_hdl_cholesterol, low).
disease_direction(low_he4, low).
disease_direction(high_he4, high).
disease_direction(low_hematocrit, low).
disease_direction(high_hematocrit, high).
disease_direction(anemia_indicator, low).
disease_direction(high_hemoglobin_indicator, high).
disease_direction(low_hemoglobin_a, low).
disease_direction(high_hemoglobin_a, high).
disease_direction(low_hemoglobin_a2, low).
disease_direction(high_hemoglobin_a2, high).
disease_direction(high_hemoglobin_f, high).
disease_direction(low_histamine_urine, low).
disease_direction(high_histamine_urine, high).
disease_direction(low_homa_ir, low).
disease_direction(high_homa_ir, high).
disease_direction(low_homocysteine, low).
disease_direction(high_homocysteine, high).
disease_direction(high_hs_crp, high).
disease_direction(high_troponin_t_hs, high).
disease_direction(low_hyaluronic_acid, low).
disease_direction(high_hyaluronic_acid, high).
disease_direction(low_iga, low).
disease_direction(high_iga, high).
disease_direction(low_ige, low).
disease_direction(high_ige, high).
disease_direction(low_igf1, low).
disease_direction(high_igf1, high).
disease_direction(low_igfbp3, low).
disease_direction(high_igfbp3, high).
disease_direction(low_igg, low).
disease_direction(high_igg, high).
disease_direction(low_igg4, low).
disease_direction(high_igg4, high).
disease_direction(low_igm, low).
disease_direction(high_igm, high).
disease_direction(low_immature_granulocytes, low).
disease_direction(high_immature_granulocytes, high).
disease_direction(low_immature_platelet_fraction, low).
disease_direction(high_immature_platelet_fraction, high).
disease_direction(low_immature_reticulocyte_fraction, low).
disease_direction(high_immature_reticulocyte_fraction, high).
disease_direction(high_immune_complexes, high).
disease_direction(high_indirect_bili, high).
disease_direction(low_inr, low).
disease_direction(high_inr, high).
disease_direction(low_interleukin_6, low).
disease_direction(high_interleukin_6, high).
disease_direction(low_ionized_calcium, low).
disease_direction(high_ionized_calcium, high).
disease_direction(low_kappa_lambda_ratio, low).
disease_direction(high_kappa_lambda_ratio, high).
disease_direction(low_lactate, low).
disease_direction(high_lactate, high).
disease_direction(low_ldh, low).
disease_direction(high_ldh, high).
disease_direction(high_ldl, high).
disease_direction(low_ldl_particle_number, low).
disease_direction(high_ldl_particle_number, high).
disease_direction(low_leptin, low).
disease_direction(high_leptin, high).
disease_direction(low_levetiracetam, low).
disease_direction(high_levetiracetam, high).
disease_direction(low_lh_male, low).
disease_direction(high_lh_male, high).
disease_direction(low_lipase, low).
disease_direction(high_lipase, high).
disease_direction(high_lpa, high).
disease_direction(low_lithium, low).
disease_direction(high_lithium, high).
disease_direction(low_liver_stiffness, low).
disease_direction(high_liver_stiffness, high).
disease_direction(low_lp_pla2, low).
disease_direction(high_lp_pla2, high).
disease_direction(low_lymphocytes, low).
disease_direction(high_lymphocytes, high).
disease_direction(hypomagnesemia, low).
disease_direction(hypermagnesemia, high).
disease_direction(low_mch, low).
disease_direction(high_mch, high).
disease_direction(low_mchc, low).
disease_direction(high_mchc, high).
disease_direction(low_mcv, low).
disease_direction(high_mcv, high).
disease_direction(low_mean_arterial_pressure, low).
disease_direction(high_mean_arterial_pressure, high).
disease_direction(low_mean_platelet_volume, low).
disease_direction(high_mean_platelet_volume, high).
disease_direction(high_methemoglobin, high).
disease_direction(high_methylmalonic_acid, high).
disease_direction(low_mixed_venous_oxygen_saturation, low).
disease_direction(high_mixed_venous_oxygen_saturation, high).
disease_direction(low_monocytes, low).
disease_direction(high_monocytes, high).
disease_direction(low_cortisol_am, low).
disease_direction(high_cortisol_am, high).
disease_direction(low_myeloperoxidase, low).
disease_direction(high_myeloperoxidase, high).
disease_direction(high_myoglobin, high).
disease_direction(low_neuron_specific_enolase, low).
disease_direction(high_neuron_specific_enolase, high).
disease_direction(low_neutrophil_lymphocyte_ratio, low).
disease_direction(high_neutrophil_lymphocyte_ratio, high).
disease_direction(low_neutrophils, low).
disease_direction(high_neutrophils, high).
disease_direction(low_cd56_count, low).
disease_direction(high_cd56_count, high).
disease_direction(high_non_hdl_cholesterol, high).
disease_direction(high_nt_probnp, high).
disease_direction(high_ogtt_2h_glucose, high).
disease_direction(low_oh_progesterone_17, low).
disease_direction(high_oh_progesterone_17, high).
disease_direction(low_omega3_index, low).
disease_direction(high_omega3_index, high).
disease_direction(low_osteocalcin, low).
disease_direction(high_osteocalcin, high).
disease_direction(low_oxygen_saturation, low).
disease_direction(high_oxygen_saturation, high).
disease_direction(low_p1np, low).
disease_direction(high_p1np, high).
disease_direction(low_p50_oxygen, low).
disease_direction(high_p50_oxygen, high).
disease_direction(low_paco2, low).
disease_direction(high_paco2, high).
disease_direction(low_pai1_antigen, low).
disease_direction(high_pai1_antigen, high).
disease_direction(low_pao2, low).
disease_direction(high_pao2, high).
disease_direction(low_pepsinogen_i, low).
disease_direction(high_pepsinogen_i, high).
disease_direction(low_pepsinogen_ii, low).
disease_direction(high_pepsinogen_ii, high).
disease_direction(low_pepsinogen_ratio, low).
disease_direction(high_pepsinogen_ratio, high).
disease_direction(low_phenobarbital, low).
disease_direction(high_phenobarbital, high).
disease_direction(low_phenylalanine, low).
disease_direction(high_phenylalanine, high).
disease_direction(low_phenytoin, low).
disease_direction(high_phenytoin, high).
disease_direction(hypophosphatemia, low).
disease_direction(hyperphosphatemia, high).
disease_direction(low_phospholipids_total, low).
disease_direction(high_phospholipids_total, high).
disease_direction(high_plasma_dopamine, high).
disease_direction(low_plasma_free_hemoglobin, low).
disease_direction(high_plasma_free_hemoglobin, high).
disease_direction(high_plasma_metanephrine, high).
disease_direction(high_plasma_normetanephrine, high).
disease_direction(low_plasma_renin_activity, low).
disease_direction(high_plasma_renin_activity, high).
disease_direction(low_plasma_viscosity, low).
disease_direction(high_plasma_viscosity, high).
disease_direction(low_plasminogen, low).
disease_direction(high_plasminogen, high).
disease_direction(low_platelet_closure_time_adp, low).
disease_direction(high_platelet_closure_time_adp, high).
disease_direction(low_platelet_closure_time_epinephrine, low).
disease_direction(high_platelet_closure_time_epinephrine, high).
disease_direction(low_platelet_distribution_width, low).
disease_direction(high_platelet_distribution_width, high).
disease_direction(low_platelet_large_cell_ratio, low).
disease_direction(high_platelet_large_cell_ratio, high).
disease_direction(low_platelet_lymphocyte_ratio, low).
disease_direction(high_platelet_lymphocyte_ratio, high).
disease_direction(low_plateletcrit, low).
disease_direction(high_plateletcrit, high).
disease_direction(thrombocytopenia, low).
disease_direction(thrombocytosis, high).
disease_direction(low_pleural_fluid_ph, low).
disease_direction(high_pleural_fluid_ph, high).
disease_direction(high_porphyrins_total, high).
disease_direction(hypokalemia, low).
disease_direction(hyperkalemia, high).
disease_direction(low_prealbumin, low).
disease_direction(high_prealbumin, high).
disease_direction(high_procalcitonin, high).
disease_direction(low_progesterone, low).
disease_direction(high_progesterone, high).
disease_direction(low_proinsulin, low).
disease_direction(high_proinsulin, high).
disease_direction(low_prolactin, low).
disease_direction(high_prolactin, high).
disease_direction(low_protein_c, low).
disease_direction(high_protein_c, high).
disease_direction(low_protein_s, low).
disease_direction(high_protein_s, high).
disease_direction(high_psa, high).
disease_direction(low_pt, low).
disease_direction(high_pt, high).
disease_direction(low_pth, low).
disease_direction(high_pth, high).
disease_direction(high_pthrp, high).
disease_direction(low_pyruvate, low).
disease_direction(high_pyruvate, high).
disease_direction(low_random_glucose, low).
disease_direction(high_random_glucose, high).
disease_direction(low_rbc_count, low).
disease_direction(high_rbc_count, high).
disease_direction(low_rbc_folate, low).
disease_direction(high_rbc_folate, high).
disease_direction(low_rdw, low).
disease_direction(high_rdw, high).
disease_direction(low_rdw_sd, low).
disease_direction(high_rdw_sd, high).
disease_direction(low_reptilase_time, low).
disease_direction(high_reptilase_time, high).
disease_direction(low_respiratory_rate, low).
disease_direction(high_respiratory_rate, high).
disease_direction(low_resting_heart_rate, low).
disease_direction(high_resting_heart_rate, high).
disease_direction(low_reticulocyte_absolute_count, low).
disease_direction(high_reticulocyte_absolute_count, high).
disease_direction(low_reticulocyte_hemoglobin, low).
disease_direction(high_reticulocyte_hemoglobin, high).
disease_direction(low_reticulocytes, low).
disease_direction(high_reticulocytes, high).
disease_direction(low_retinol_binding_protein, low).
disease_direction(high_retinol_binding_protein, high).
disease_direction(low_reverse_t3, low).
disease_direction(high_reverse_t3, high).
disease_direction(high_rf, high).
disease_direction(low_riboflavin_b2, low).
disease_direction(high_riboflavin_b2, high).
disease_direction(low_s100b, low).
disease_direction(high_s100b, high).
disease_direction(low_salicylate, low).
disease_direction(high_salicylate, high).
disease_direction(high_salivary_cortisol_midnight, high).
disease_direction(low_scc_antigen, low).
disease_direction(high_scc_antigen, high).
disease_direction(low_selenium, low).
disease_direction(high_selenium, high).
disease_direction(low_serum_amyloid_a, low).
disease_direction(high_serum_amyloid_a, high).
disease_direction(low_serum_bile_acids, low).
disease_direction(high_serum_bile_acids, high).
disease_direction(high_chromium, high).
disease_direction(low_serum_copper, low).
disease_direction(high_serum_copper, high).
disease_direction(low_serum_cystatin_c, low).
disease_direction(high_serum_cystatin_c, high).
disease_direction(low_folate, low).
disease_direction(low_serum_iron, low).
disease_direction(high_serum_iron, high).
disease_direction(low_serum_osmolality, low).
disease_direction(high_serum_osmolality, high).
disease_direction(low_shbg, low).
disease_direction(high_shbg, high).
disease_direction(hyponatremia, low).
disease_direction(hypernatremia, high).
disease_direction(low_soluble_il2_receptor, low).
disease_direction(high_soluble_il2_receptor, high).
disease_direction(low_soluble_st2, low).
disease_direction(high_soluble_st2, high).
disease_direction(low_soluble_transferrin_receptor, low).
disease_direction(high_soluble_transferrin_receptor, high).
disease_direction(low_sperm_density, low).
disease_direction(high_sperm_density, high).
disease_direction(low_synovial_wbc, low).
disease_direction(high_synovial_wbc, high).
disease_direction(low_systolic_blood_pressure, low).
disease_direction(high_systolic_blood_pressure, high).
disease_direction(low_t3, low).
disease_direction(high_t3, high).
disease_direction(low_t3_resin_uptake, low).
disease_direction(high_t3_resin_uptake, high).
disease_direction(low_t4, low).
disease_direction(high_t4, high).
disease_direction(low_tacrolimus, low).
disease_direction(high_tacrolimus, high).
disease_direction(low_testosterone_total, low).
disease_direction(high_testosterone_total, high).
disease_direction(low_theophylline, low).
disease_direction(high_theophylline, high).
disease_direction(low_thiamine, low).
disease_direction(high_thiamine, high).
disease_direction(low_thrombin_time, low).
disease_direction(high_thrombin_time, high).
disease_direction(high_thyroglobulin, high).
disease_direction(low_thyroid_stimulating_immunoglobulin, low).
disease_direction(high_thyroid_stimulating_immunoglobulin, high).
disease_direction(low_thyroxine_binding_globulin, low).
disease_direction(high_thyroxine_binding_globulin, high).
disease_direction(low_tibc, low).
disease_direction(high_tibc, high).
disease_direction(high_tissue_transglutaminase_igg, high).
disease_direction(low_tnf_alpha, low).
disease_direction(high_tnf_alpha, high).
disease_direction(low_bilirubin, low).
disease_direction(high_bilirubin, high).
disease_direction(low_total_carnitine, low).
disease_direction(high_total_carnitine, high).
disease_direction(high_total_cholesterol, high).
disease_direction(low_total_lung_capacity_percent, low).
disease_direction(high_total_lung_capacity_percent, high).
disease_direction(hypoproteinemia, low).
disease_direction(hyperproteinemia, high).
disease_direction(low_tpa_antigen, low).
disease_direction(high_tpa_antigen, high).
disease_direction(low_transferrin, low).
disease_direction(high_transferrin, high).
disease_direction(low_transferrin_saturation, low).
disease_direction(high_transferrin_saturation, high).
disease_direction(high_triglycerides, high).
disease_direction(low_troponin_i, low).
disease_direction(high_troponin_i, high).
disease_direction(high_troponin_i_hs, high).
disease_direction(high_troponin_t, high).
disease_direction(high_tryptase, high).
disease_direction(low_tsh_pattern, low).
disease_direction(high_tsh_pattern, high).
disease_direction(high_ttg_iga, high).
disease_direction(low_urea_clearance_standard, low).
disease_direction(high_urea_clearance_standard, high).
disease_direction(low_uric_acid, low).
disease_direction(high_uric_acid, high).
disease_direction(low_urine_5hiaa, low).
disease_direction(high_urine_5hiaa, high).
disease_direction(low_urine_acr, low).
disease_direction(high_urine_acr, high).
disease_direction(low_urine_albumin_24h, low).
disease_direction(high_urine_albumin_24h, high).
disease_direction(low_urine_albumin_concentration, low).
disease_direction(high_urine_albumin_concentration, high).
disease_direction(low_urine_aldosterone_24h, low).
disease_direction(high_urine_aldosterone_24h, high).
disease_direction(low_urine_arsenic, low).
disease_direction(high_urine_arsenic, high).
disease_direction(low_urine_bacteria_count, low).
disease_direction(high_urine_bacteria_count, high).
disease_direction(low_urine_beta2_microglobulin, low).
disease_direction(high_urine_beta2_microglobulin, high).
disease_direction(low_urine_calcium_24h, low).
disease_direction(high_urine_calcium_24h, high).
disease_direction(low_urine_calcium_creatinine_ratio, low).
disease_direction(high_urine_calcium_creatinine_ratio, high).
disease_direction(low_urine_chloride_24h, low).
disease_direction(high_urine_chloride_24h, high).
disease_direction(low_urine_citrate_24h, low).
disease_direction(high_urine_citrate_24h, high).
disease_direction(low_urine_copper_24h, low).
disease_direction(high_urine_copper_24h, high).
disease_direction(low_urine_coproporphyrin_24h, low).
disease_direction(high_urine_coproporphyrin_24h, high).
disease_direction(high_urine_creatine_24h, high).
disease_direction(low_urine_creatinine_24h, low).
disease_direction(high_urine_creatinine_24h, high).
disease_direction(low_urine_creatinine_spot, low).
disease_direction(high_urine_creatinine_spot, high).
disease_direction(low_urine_cystine_24h, low).
disease_direction(high_urine_cystine_24h, high).
disease_direction(low_urine_delta_ala, low).
disease_direction(high_urine_delta_ala, high).
disease_direction(low_urine_dopamine_24h, low).
disease_direction(high_urine_dopamine_24h, high).
disease_direction(low_urine_epinephrine_24h, low).
disease_direction(high_urine_epinephrine_24h, high).
disease_direction(low_urine_epithelial_cells, low).
disease_direction(high_urine_epithelial_cells, high).
disease_direction(low_urine_free_cortisol, low).
disease_direction(high_urine_free_cortisol, high).
disease_direction(low_urine_glucose_quantitative, low).
disease_direction(high_urine_glucose_quantitative, high).
disease_direction(low_urine_hva_24h, low).
disease_direction(high_urine_hva_24h, high).
disease_direction(low_urine_hydroxycorticosteroids_17, low).
disease_direction(high_urine_hydroxycorticosteroids_17, high).
disease_direction(low_urine_iodine, low).
disease_direction(high_urine_iodine, high).
disease_direction(low_urine_ketones_quantitative, low).
disease_direction(high_urine_ketones_quantitative, high).
disease_direction(low_urine_ketosteroids_17, low).
disease_direction(high_urine_ketosteroids_17, high).
disease_direction(low_urine_magnesium_24h, low).
disease_direction(high_urine_magnesium_24h, high).
disease_direction(high_urine_metanephrine_24h, high).
disease_direction(low_urine_ngal, low).
disease_direction(high_urine_ngal, high).
disease_direction(low_urine_norepinephrine_24h, low).
disease_direction(high_urine_norepinephrine_24h, high).
disease_direction(high_urine_normetanephrine_24h, high).
disease_direction(low_urine_ntx, low).
disease_direction(high_urine_ntx, high).
disease_direction(low_urine_osmolality, low).
disease_direction(high_urine_osmolality, high).
disease_direction(low_urine_oxalate_24h, low).
disease_direction(high_urine_oxalate_24h, high).
disease_direction(low_urine_ph, low).
disease_direction(high_urine_ph, high).
disease_direction(low_urine_phosphorus_24h, low).
disease_direction(high_urine_phosphorus_24h, high).
disease_direction(low_urine_porphobilinogen, low).
disease_direction(high_urine_porphobilinogen, high).
disease_direction(low_urine_potassium_24h, low).
disease_direction(high_urine_potassium_24h, high).
disease_direction(low_urine_pregnanetriol_24h, low).
disease_direction(high_urine_pregnanetriol_24h, high).
disease_direction(low_urine_protein_24h, low).
disease_direction(high_urine_protein_24h, high).
disease_direction(low_urine_protein_concentration, low).
disease_direction(high_urine_protein_concentration, high).
disease_direction(high_urine_pcr, high).
disease_direction(low_urine_rbc, low).
disease_direction(high_urine_rbc, high).
disease_direction(low_urine_sodium_24h, low).
disease_direction(high_urine_sodium_24h, high).
disease_direction(low_urine_specific_gravity, low).
disease_direction(high_urine_specific_gravity, high).
disease_direction(low_urine_sulfate_24h, low).
disease_direction(high_urine_sulfate_24h, high).
disease_direction(low_urine_total_metanephrines, low).
disease_direction(high_urine_total_metanephrines, high).
disease_direction(low_urine_urea_24h, low).
disease_direction(high_urine_urea_24h, high).
disease_direction(low_urine_urea_nitrogen_24h, low).
disease_direction(high_urine_urea_nitrogen_24h, high).
disease_direction(low_urine_uric_acid_24h, low).
disease_direction(high_urine_uric_acid_24h, high).
disease_direction(low_urine_urobilinogen, low).
disease_direction(high_urine_urobilinogen, high).
disease_direction(low_urine_uroporphyrin_24h, low).
disease_direction(high_urine_uroporphyrin_24h, high).
disease_direction(low_urine_vma_24h, low).
disease_direction(high_urine_vma_24h, high).
disease_direction(low_urine_volume_24h, low).
disease_direction(high_urine_volume_24h, high).
disease_direction(low_urine_wbc, low).
disease_direction(high_urine_wbc, high).
disease_direction(low_valproic_acid, low).
disease_direction(high_valproic_acid, high).
disease_direction(low_vancomycin_trough, low).
disease_direction(high_vancomycin_trough, high).
disease_direction(low_venous_pco2, low).
disease_direction(high_venous_pco2, high).
disease_direction(low_venous_ph, low).
disease_direction(high_venous_ph, high).
disease_direction(high_vip, high).
disease_direction(low_viscosity_serum, low).
disease_direction(high_viscosity_serum, high).
disease_direction(low_vitamin_a, low).
disease_direction(high_vitamin_a, high).
disease_direction(low_vitamin_b12, low).
disease_direction(high_vitamin_b12, high).
disease_direction(low_vitamin_b6, low).
disease_direction(high_vitamin_b6, high).
disease_direction(low_vitamin_c, low).
disease_direction(high_vitamin_c, high).
disease_direction(low_vitamin_d, low).
disease_direction(high_vitamin_d, high).
disease_direction(low_vitamin_e, low).
disease_direction(high_vitamin_e, high).
disease_direction(low_vitamin_k1, low).
disease_direction(high_vitamin_k1, high).
disease_direction(low_vldl_cholesterol, low).
disease_direction(high_vldl_cholesterol, high).
disease_direction(low_von_willebrand_factor_activity, low).
disease_direction(high_von_willebrand_factor_activity, high).
disease_direction(low_waist_circumference, low).
disease_direction(high_waist_circumference, high).
disease_direction(low_waist_hip_ratio, low).
disease_direction(high_waist_hip_ratio, high).
disease_direction(leukopenia, low).
disease_direction(leukocytosis, high).
disease_direction(low_zinc, low).
disease_direction(high_zinc, high).

% ==================================================
% HELPER & DIAGNOSIS RULES
% Supports both disease/4 and disease/5 + legacy aliases
% ==================================================

resolve_test(Test, CanonicalTest) :-
    nonvar(Test),
    test_alias(Test, CanonicalTest),
    !.
resolve_test(Test, Test).

disease_range(Disease, Test, Low, High, _Sex) :-
    disease(Disease, Test, Low, High).

disease_range(Disease, Test, Low, High, Sex) :-
    disease(Disease, Test, Low, High, Sex).

% LOW RESULT
diagnose(Test, Value, Sex, possible(Disease, low)) :-
    resolve_test(Test, CanonicalTest),
    disease_range(Disease, CanonicalTest, Low, _, Sex),
    disease_direction(Disease, low),
    Value < Low,
    !.

% HIGH RESULT
diagnose(Test, Value, Sex, possible(Disease, high)) :-
    resolve_test(Test, CanonicalTest),
    disease_range(Disease, CanonicalTest, _, High, Sex),
    disease_direction(Disease, high),
    Value > High,
    !.

% NORMAL RESULT
diagnose(Test, Value, Sex, normal) :-
    resolve_test(Test, CanonicalTest),
    once((
        disease_range(_, CanonicalTest, Low, High, Sex),
        Value >= Low,
        Value =< High
    )).
"""


def seed_db(db: Session) -> None:
    from app.database.catalog_seed import seed_catalog

    seed_catalog(db)
