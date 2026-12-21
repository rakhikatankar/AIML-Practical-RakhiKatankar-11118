marks(rahul,90).
marks(priya,65).
marks(amit,30).

topper(X) :- marks(X,M), M>=80.
average(X) :- marks(X,M), M>=40, M<80.
fail(X) :- marks(X,M), M<40.
