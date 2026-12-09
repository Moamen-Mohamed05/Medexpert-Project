:- use_module(library(http/json)).

:- dynamic patient_reading/3.
:- dynamic patient_context/2.
:- dynamic loaded_rule_module/1.

:- initialization(load_runtime_data).
:- initialization(main, main).

load_runtime_data :-
    source_file(load_runtime_data, EngineFile),
    file_directory_name(EngineFile, EngineDirectory),
    catalog_facts_path(EngineDirectory, FactsPath),
    load_files(FactsPath, [silent(true)]),
    directory_file_path(EngineDirectory, rules, RulesDirectory),
    directory_file_path(RulesDirectory, '*.pl', RulesPattern),
    expand_file_name(RulesPattern, RuleFiles),
    maplist(load_rule_file, RuleFiles).

catalog_facts_path(EngineDirectory, FactsPath) :-
    (   getenv('MEDEXPERT_FACTS_PATH', ConfiguredPath),
        ConfiguredPath \= ''
    ->  absolute_file_name(ConfiguredPath, FactsPath, [access(read)])
    ;   directory_file_path(EngineDirectory, '../db_synced_facts.pl', RelativePath),
        absolute_file_name(RelativePath, FactsPath, [access(read)])
    ).

load_rule_file(RuleFile) :-
    load_files(RuleFile, [imports([]), silent(true)]),
    file_base_name(RuleFile, FileName),
    file_name_extension(Module, pl, FileName),
    assertz(loaded_rule_module(Module)).

main :-
    catch(
        (   read_request(Input),
            evaluate_request(Input, Output),
            json_write_dict(current_output, Output, [width(0)]),
            nl
        ),
        Error,
        (   print_message(error, Error),
            halt(1)
        )
    ),
    halt(0).

read_request(Request) :-
    current_prolog_flag(argv, Arguments),
    (   Arguments = [InputPath|_]
    ->  setup_call_cleanup(
            open(InputPath, read, Input, [encoding(utf8)]),
            json_read_dict(Input, Request),
            close(Input)
        )
    ;   json_read_dict(user_input, Request)
    ).

evaluate_request(Input, Output) :-
    get_dict(disease_code, Input, DiseaseValue),
    json_atom(DiseaseValue, DiseaseCode),
    get_dict(verified_rows, Input, Rows),
    request_context(Input, Age, Sex),
    setup_call_cleanup(
        true,
        (
            retractall(patient_reading(_, _, _)),
            retractall(patient_context(_, _)),
            assertz(patient_context(Age, Sex)),
            maplist(assert_patient_reading, Rows),
            build_result(DiseaseCode, Output)
        ),
        (
            retractall(patient_reading(_, _, _)),
            retractall(patient_context(_, _))
        )
    ).

request_context(Input, Age, Sex) :-
    (   get_dict(patient_context, Input, Context)
    ->  json_optional_number(Context, age, Age),
        json_optional_atom(Context, sex, Sex)
    ;   json_optional_number(Input, age, Age),
        json_optional_atom(Input, sex, Sex)
    ).

json_optional_number(Dict, Key, Value) :-
    (   get_dict(Key, Dict, JsonValue),
        json_number(JsonValue, Value)
    ->  true
    ;   Value = none
    ).

json_optional_atom(Dict, Key, Value) :-
    (   get_dict(Key, Dict, JsonValue),
        json_atom(JsonValue, Value)
    ->  true
    ;   Value = none
    ).

json_atom(@(null), none) :- !.
json_atom(Value, Value) :-
    atom(Value),
    !.
json_atom(Value, Atom) :-
    string(Value),
    !,
    atom_string(Atom, Value).
json_atom(Value, Atom) :-
    term_to_atom(Value, Atom).

json_number(@(null), none) :- !.
json_number(Value, Value) :-
    number(Value),
    !.
json_number(Value, Number) :-
    string(Value),
    catch(number_string(Number, Value), _, fail),
    number(Number).

assert_patient_reading(Row) :-
    (   get_dict(test_code, Row, TestValue),
        json_atom(TestValue, TestCode),
        TestCode \= none,
        get_dict(value, Row, ValueJson),
        json_number(ValueJson, Value),
        number(Value)
    ->  json_optional_atom(Row, unit, Unit),
        assertz(patient_reading(TestCode, Value, Unit))
    ;   true
    ).

build_result(DiseaseCode, Result) :-
    findall(
        Missing,
        missing_required_test(DiseaseCode, Missing),
        MissingTests
    ),
    findall(Marker, abnormal_marker(DiseaseCode, Marker), AbnormalMarkers),
    selected_rules(DiseaseCode, AbnormalMarkers, TriggeredRules),
    risk_level(DiseaseCode, MissingTests, AbnormalMarkers, RiskLevel),
    screening_status(RiskLevel, ScreeningStatus),
    summary_text(RiskLevel, MissingTests, AbnormalMarkers, Summary),
    db_disease(DiseaseCode, DiseaseName),
    length(AbnormalMarkers, AbnormalCount),
    Result = _{
        disease_code: DiseaseCode,
        disease_name: DiseaseName,
        status: preliminary_screening,
        screening_status: ScreeningStatus,
        summary: Summary,
        risk_level: RiskLevel,
        triggered_rules: TriggeredRules,
        abnormal_markers: AbnormalMarkers,
        missing_required_tests: MissingTests,
        missing_test_codes: MissingCodes,
        abnormal_marker_count: AbnormalCount,
        disclaimer: "Preliminary laboratory screening support only; this is not a diagnosis."
    },
    maplist(missing_test_code, MissingTests, MissingCodes).

missing_required_test(DiseaseCode, Missing) :-
    db_disease_test(DiseaseCode, TestCode, true),
    \+ patient_reading(TestCode, _, _),
    db_test(TestCode, TestName, _, _, _),
    Missing = _{test_code: TestCode, test_name: TestName}.

missing_test_code(Missing, Code) :-
    get_dict(test_code, Missing, Code).

abnormal_marker(DiseaseCode, Marker) :-
    patient_reading(TestCode, Value, Unit),
    relevant_test(DiseaseCode, TestCode),
    reading_evaluation(
        TestCode,
        Value,
        Unit,
        Flag,
        CanonicalValue,
        CanonicalUnit,
        RefMin,
        RefMax
    ),
    Flag \= normal,
    direction_matches(DiseaseCode, Flag),
    db_test(TestCode, TestName, _, _, _),
    reference_range_text(RefMin, RefMax, CanonicalUnit, ReferenceRange),
    Marker = _{
        test_code: TestCode,
        test_name: TestName,
        value: CanonicalValue,
        unit: CanonicalUnit,
        flag: Flag,
        reference_range: ReferenceRange
    }.

direction_matches(DiseaseCode, Flag) :-
    db_disease_direction(DiseaseCode, Direction),
    !,
    Direction == Flag.
direction_matches(DiseaseCode, _) :-
    \+ db_disease_direction(DiseaseCode, _).

relevant_test(DiseaseCode, TestCode) :-
    db_disease_test(DiseaseCode, TestCode, _).
relevant_test(anemia_indicator, rbc).

reading_evaluation(TestCode, Value, Unit, Flag, CanonicalValue, CanonicalUnit, RefMin, RefMax) :-
    db_test(TestCode, _, CanonicalUnit, BoundMin, BoundMax),
    convert_to_canonical(TestCode, Value, Unit, CanonicalUnit, CanonicalValue),
    reference_bounds(TestCode, BoundMin, BoundMax, RefMin, RefMax),
    reference_flag(CanonicalValue, RefMin, RefMax, Flag).

convert_to_canonical(_, Value, none, _, Value) :- !.
convert_to_canonical(_TestCode, Value, Unit, CanonicalUnit, CanonicalValue) :-
    unit_matches(Unit, CanonicalUnit),
    !,
    CanonicalValue = Value.
convert_to_canonical(TestCode, Value, Unit, CanonicalUnit, CanonicalValue) :-
    db_unit_conversion(TestCode, FromUnit, ToUnit, Multiplier, Offset),
    unit_matches(Unit, FromUnit),
    unit_matches(CanonicalUnit, ToUnit),
    !,
    CanonicalValue is Value * Multiplier + Offset.
convert_to_canonical(TestCode, Value, Unit, CanonicalUnit, CanonicalValue) :-
    db_unit_conversion(TestCode, FromUnit, ToUnit, Multiplier, Offset),
    unit_matches(CanonicalUnit, FromUnit),
    unit_matches(Unit, ToUnit),
    Multiplier =\= 0,
    !,
    CanonicalValue is (Value - Offset) / Multiplier.

unit_matches(Left, Right) :-
    downcase_atom(Left, LeftLower),
    downcase_atom(Right, RightLower),
    normalize_space(atom(LeftNormalized), LeftLower),
    normalize_space(atom(RightNormalized), RightLower),
    LeftNormalized == RightNormalized.

reference_bounds(TestCode, BoundMin, BoundMax, RefMin, RefMax) :-
    patient_context(_, Sex),
    findall(
        Min-Max,
        (   Sex \= none,
            db_reference_range(TestCode, Min, Max, Sex)
        ),
        SexRanges
    ),
    (   SexRanges \= []
    ->  aggregate_ranges(SexRanges, RefMin, RefMax)
    ;   findall(Min-Max, db_reference_range(TestCode, Min, Max, none), NeutralRanges),
        (   NeutralRanges \= []
        ->  aggregate_ranges(NeutralRanges, RefMin, RefMax)
        ;   RefMin = BoundMin,
            RefMax = BoundMax
        )
    ).

aggregate_ranges(Ranges, Min, Max) :-
    findall(Value, member(Value-_, Ranges), Minimums),
    findall(Value, member(_-Value, Ranges), Maximums),
    min_list(Minimums, Min),
    max_list(Maximums, Max).

reference_flag(Value, Min, _Max, low) :-
    number(Min),
    Value < Min,
    !.
reference_flag(Value, _, Max, high) :-
    number(Max),
    Value > Max,
    !.
reference_flag(_, _, _, normal).

reference_range_text(Min, Max, Unit, Text) :-
    (   number(Min),
        number(Max)
    ->  format(string(Text), "~w–~w ~w", [Min, Max, Unit])
    ;   Text = "Reference range unavailable"
    ).

selected_rules(DiseaseCode, _, Rules) :-
    dedicated_rule_module(DiseaseCode, Module),
    !,
    findall(
        Rule,
        call(Module:screen_rule(DiseaseCode, Rule)),
        Rules
    ).
selected_rules(DiseaseCode, AbnormalMarkers, Rules) :-
    findall(
        Rule,
        fallback_rule(DiseaseCode, AbnormalMarkers, Rule),
        Rules
    ).

dedicated_rule_module(DiseaseCode, Module) :-
    loaded_rule_module(Module),
    call(Module:supports_disease(DiseaseCode)),
    !.

fallback_rule(DiseaseCode, Markers, Rule) :-
    db_disease_test(DiseaseCode, TestCode, true),
    member(Marker, Markers),
    get_dict(test_code, Marker, TestCode),
    get_dict(flag, Marker, Flag),
    get_dict(test_name, Marker, TestName),
    get_dict(value, Marker, Value),
    get_dict(unit, Marker, Unit),
    get_dict(reference_range, Marker, ReferenceRange),
    format(
        string(Evidence),
        "~w: ~w ~w is ~w; catalog reference range ~w.",
        [TestName, Value, Unit, Flag, ReferenceRange]
    ),
    Rule = _{
        rule_id: "DB-FALLBACK-REFERENCE-RANGE",
        description: "Preliminary database-backed screening found a mapped result outside its catalog reference range.",
        evidence: [Evidence]
    }.

generic_screening_rule(DiseaseCode, Prefix, Description, Rule) :-
    db_disease_test(DiseaseCode, TestCode, true),
    patient_reading(TestCode, Value, Unit),
    reading_evaluation(TestCode, Value, Unit, Flag, _, _, _, _),
    Flag \= normal,
    direction_matches(DiseaseCode, Flag),
    marker_evidence(TestCode, Value, Unit, Flag, Evidence),
    db_test(TestCode, _, _, _, _),
    format(string(RuleId), "~w-~w-~w", [Prefix, TestCode, Flag]),
    Rule = _{
        rule_id: RuleId,
        description: Description,
        evidence: [Evidence]
    }.

anemia_pattern_rule(Rule) :-
    patient_reading(hemoglobin, HemoglobinValue, HemoglobinUnit),
    reading_evaluation(hemoglobin, HemoglobinValue, HemoglobinUnit, low, _, _, _, _),
    patient_reading(rbc, RbcValue, RbcUnit),
    reading_evaluation(rbc, RbcValue, RbcUnit, low, _, _, _, _),
    marker_evidence(hemoglobin, HemoglobinValue, HemoglobinUnit, low, HemoglobinEvidence),
    marker_evidence(rbc, RbcValue, RbcUnit, low, RbcEvidence),
    Rule = _{
        rule_id: "ANEMIA-LOW-HEMOGLOBIN-AND-RBC",
        description: "Preliminary anemia-pattern screening: both hemoglobin and red blood cell count are below catalog reference ranges.",
        evidence: [HemoglobinEvidence, RbcEvidence]
    }.

marker_evidence(TestCode, Value, Unit, Flag, Evidence) :-
    db_test(TestCode, TestName, _, _, _),
    reading_evaluation(
        TestCode,
        Value,
        Unit,
        Flag,
        CanonicalValue,
        CanonicalUnit,
        RefMin,
        RefMax
    ),
    atom_string(Flag, FlagText),
    (   CanonicalUnit == none
    ->  DisplayUnit = "unit not supplied"
    ;   atom_string(CanonicalUnit, DisplayUnit)
    ),
    reference_range_text(RefMin, RefMax, DisplayUnit, ReferenceRange),
    patient_context(_, Sex),
    (   Sex == none
    ->  SexText = "unspecified"
    ;   atom_string(Sex, SexText)
    ),
    format(
        string(Evidence),
        "~w: ~w ~w flagged ~w against the ~w catalog reference range for ~w.",
        [TestName, CanonicalValue, DisplayUnit, FlagText, ReferenceRange, SexText]
    ).

risk_level(_, [_|_], _, incomplete_data) :- !.
risk_level(_, [], [_|_], elevated) :- !.
risk_level(DiseaseCode, [], [], borderline) :-
    once(
        (   relevant_test(DiseaseCode, TestCode),
            patient_reading(TestCode, Value, Unit),
            reading_evaluation(
                TestCode,
                Value,
                Unit,
                normal,
                CanonicalValue,
                _,
                RefMin,
                RefMax
            ),
            (   number(RefMin),
                CanonicalValue =:= RefMin
            ;   number(RefMax),
                CanonicalValue =:= RefMax
            )
        )
    ),
    !.
risk_level(_, [], [], normal).

screening_status(incomplete_data, "incomplete_data") :- !.
screening_status(elevated, "outside_reference_ranges") :- !.
screening_status(borderline, "at_reference_boundary") :- !.
screening_status(normal, "within_reference_ranges").

summary_text(incomplete_data, Missing, _, Summary) :-
    !,
    length(Missing, Count),
    format(
        string(Summary),
        "Preliminary screening is incomplete: ~d required mapped test(s) are missing.",
        [Count]
    ).
summary_text(elevated, _, Markers, Summary) :-
    !,
    length(Markers, Count),
    format(
        string(Summary),
        "Preliminary screening found ~d result(s) outside synchronized catalog reference ranges; review with a qualified clinician.",
        [Count]
    ).
summary_text(borderline, _, _, "A verified result is exactly at a synchronized catalog reference boundary; review it in clinical context.").
summary_text(normal, _, _, "No verified result was outside the synchronized catalog reference ranges. This is not a diagnosis.").

