symptom(car_not_starting).
symptom(battery_dead).
symptom(headlight_dim).

diagnosis(battery_problem) :-
    symptom(battery_dead).

diagnosis(battery_problem) :-
    symptom(headlight_dim).

diagnosis(engine_problem) :-
    symptom(car_not_starting),
    \+ symptom(battery_dead).
