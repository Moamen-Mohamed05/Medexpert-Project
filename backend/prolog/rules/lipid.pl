:- module(lipid, [supports_disease/1, screen_rule/2]).

% Preliminary lipid-marker screening against synchronized catalog ranges.
supports_disease(DiseaseCode) :-
    user:db_disease_test(DiseaseCode, TestCode, true),
    memberchk(
        TestCode,
        [hdl_cholesterol, ldl_cholesterol, total_cholesterol, non_hdl_cholesterol,
         vldl_cholesterol, ldl_particle_number, apolipoprotein_a1, apolipoprotein_b]
    ).

screen_rule(DiseaseCode, Rule) :-
    user:generic_screening_rule(
        DiseaseCode,
        "LIPID",
        "Preliminary lipid-related laboratory marker is outside its synchronized catalog range.",
        Rule
    ).
