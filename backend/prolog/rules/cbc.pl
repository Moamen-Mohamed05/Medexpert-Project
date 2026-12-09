:- module(cbc, [supports_disease/1, screen_rule/2]).

% Preliminary CBC marker screening; findings are not diagnostic conclusions.
supports_disease(DiseaseCode) :-
    user:db_disease_test(DiseaseCode, TestCode, true),
    memberchk(
        TestCode,
        [wbc, rbc, hemoglobin, hematocrit, mcv, mch, mchc, platelets,
         absolute_neutrophil_count, absolute_lymphocyte_count, plateletcrit]
    ).

screen_rule(DiseaseCode, Rule) :-
    user:generic_screening_rule(
        DiseaseCode,
        "CBC",
        "Preliminary complete-blood-count-related marker is outside its synchronized catalog range.",
        Rule
    ).
