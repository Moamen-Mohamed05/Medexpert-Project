:- module(diabetes, [supports_disease/1, screen_rule/2]).

% Preliminary glucose-marker screening against synchronized catalog ranges.
supports_disease(DiseaseCode) :-
    user:db_disease_test(DiseaseCode, TestCode, true),
    memberchk(TestCode, [fasting_glucose, random_glucose, ogtt_2h_glucose, hba1c, glycated_albumin, homa_ir]).

screen_rule(DiseaseCode, Rule) :-
    user:generic_screening_rule(
        DiseaseCode,
        "GLUCOSE",
        "Preliminary glucose-related laboratory marker is outside its synchronized catalog range.",
        Rule
    ).
