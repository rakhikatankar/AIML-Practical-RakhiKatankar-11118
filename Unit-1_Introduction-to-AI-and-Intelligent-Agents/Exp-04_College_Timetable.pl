teaches(rahul, ai).
teaches(priya, python).
teaches(amit, ml).

classroom(ai, room101).
classroom(python, room102).
classroom(ml, room103).

subject(ai).
subject(python).
subject(ml).

timetable(F,S,R) :-
    teaches(F,S), classroom(S,R).
