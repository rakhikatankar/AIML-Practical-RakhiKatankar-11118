age(rahul,20).
age(priya,16).

voting(X) :- age(X,A), A>=18.
driving(X) :- age(X,A), A>=18.
