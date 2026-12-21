append_list([],L,L).
append_list([H|T],L,[H|R]) :- append_list(T,L,R).

reverse_list([],[]).
reverse_list([H|T],R) :-
    reverse_list(T,X), append_list(X,[H],R).

member_list(X,[X|_]).
member_list(X,[_|T]) :- member_list(X,T).

length_list([],0).
length_list([_|T],N) :- length_list(T,M), N is M+1.
