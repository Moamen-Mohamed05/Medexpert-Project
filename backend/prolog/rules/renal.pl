:- module(renal, [supports_disease/1, screen_rule/2]).

% Preliminary renal-marker screening against synchronized catalog ranges.
supports_disease(DiseaseCode) :-
    user:db_disease_test(DiseaseCode, TestCode, true),
    memberchk(
        TestCode,
        [creatinine, bun, bun_creatinine_ratio, creatinine_clearance,
         urine_acr, urine_calcium_creatinine_ratio, urine_creatinine_24h,
         urine_creatinine_spot, urine_protein_creatinine_ratio]
    ).

screen_rule(DiseaseCode, Rule) :-
    user:generic_screening_rule(
        DiseaseCode,
        "RENAL",
        "Preliminary renal-related laboratory marker is outside its synchronized catalog range.",
        Rule
    ).
