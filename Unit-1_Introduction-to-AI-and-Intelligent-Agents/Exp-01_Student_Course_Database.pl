student(rahul).
student(priya).
student(amit).

course(rahul, ai).
course(priya, python).
course(amit, ml).

enrolled(X, Y) :- course(X, Y).

% ?- enrolled(rahul, X).
