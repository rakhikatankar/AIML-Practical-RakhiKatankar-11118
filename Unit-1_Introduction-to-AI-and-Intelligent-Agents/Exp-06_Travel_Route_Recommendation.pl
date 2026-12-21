connected(indore, bhopal).
connected(bhopal, delhi).
connected(indore, mumbai).
connected(mumbai, pune).
connected(pune, delhi).

route(X,Y) :- connected(X,Y).
route(X,Y) :- connected(X,Z), route(Z,Y).
