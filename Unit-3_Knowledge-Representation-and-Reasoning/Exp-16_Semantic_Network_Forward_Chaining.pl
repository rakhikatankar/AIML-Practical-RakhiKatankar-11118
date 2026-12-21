animal(dog).
animal(cat).

mammal(X) :- animal(X).
has_fur(X) :- mammal(X).
warm_blooded(X) :- mammal(X).
