on(a,b).
on(b,c).
ontable(c).

clear(a).

valid(X,Y) :- on(X,Y).
valid(X) :- clear(X).
valid(X) :- ontable(X).
