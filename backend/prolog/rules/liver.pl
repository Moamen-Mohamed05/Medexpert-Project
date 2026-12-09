:- module(liver, [supports_disease/1, screen_rule/2]).

% Preliminary liver-marker screening against synchronized catalog ranges.
supports_disease(DiseaseCode) :-
    user:db_disease_test(DiseaseCode, TestCode, true),
    memberchk(
        TestCode,
        [alt, ast, ggt, alp, total_bilirubin, direct_bilirubin, indirect_bilirubin,
         albumin, liver_stiffness]
    ).

screen_rule(DiseaseCode, Rule) :-
    user:generic_screening_rule(
        DiseaseCode,
        "LIVER",
        "Preliminary liver-related laboratory marker is outside its synchronized catalog range.",
        Rule
    ).
