:- module(thyroid, [supports_disease/1, screen_rule/2]).

% Preliminary thyroid-marker screening against synchronized catalog ranges.
supports_disease(DiseaseCode) :-
    user:db_disease_test(DiseaseCode, TestCode, true),
    memberchk(
        TestCode,
        [tsh, free_t4, t4, free_t3, t3, anti_tpo_antibody,
         thyroid_stimulating_immunoglobulin]
    ).

screen_rule(DiseaseCode, Rule) :-
    user:generic_screening_rule(
        DiseaseCode,
        "THYROID",
        "Preliminary thyroid-related laboratory marker is outside its synchronized catalog range.",
        Rule
    ).
