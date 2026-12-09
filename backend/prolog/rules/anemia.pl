:- module(anemia, [supports_disease/1, screen_rule/2]).

% Preliminary blood-marker screening against database-synchronized reference ranges.
supports_disease(DiseaseCode) :-
    user:db_disease_test(DiseaseCode, hemoglobin, true).

screen_rule(DiseaseCode, Rule) :-
    DiseaseCode == anemia_indicator,
    user:anemia_pattern_rule(Rule).

screen_rule(DiseaseCode, Rule) :-
    user:generic_screening_rule(
        DiseaseCode,
        "ANEMIA",
        "Preliminary anemia-related laboratory marker is outside its synchronized catalog range.",
        Rule
    ).
