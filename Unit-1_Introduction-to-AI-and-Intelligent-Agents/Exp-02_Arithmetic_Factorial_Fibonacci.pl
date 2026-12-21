add(X,Y,R) :- R is X+Y.
sub(X,Y,R) :- R is X-Y.
mul(X,Y,R) :- R is X*Y.
divide(X,Y,R) :- Y =\= 0, R is X/Y.

fact(0,1).
fact(N,R) :- N>0, N1 is N-1, fact(N1,R1), R is N*R1.

fib(0,0).
fib(1,1).
fib(N,R) :- N>1, A is N-1, B is N-2,
            fib(A,X), fib(B,Y), R is X+Y.
