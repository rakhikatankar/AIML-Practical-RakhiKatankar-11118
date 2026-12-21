edge(a,b).
edge(a,c).
edge(b,d).
edge(b,e).
edge(c,f).
edge(e,g).

bfs(Start,Goal,Path) :-
    bfs_queue([[Start]],Goal,Rev),
    reverse(Rev,Path).

bfs_queue([[Goal|T]|_],Goal,[Goal|T]).
bfs_queue([Path|Rest],Goal,Result) :-
    Path=[Node|_],
    findall([Next|Path],
        (edge(Node,Next), \+ member(Next,Path)),
        New),
    append(Rest,New,Queue),
    bfs_queue(Queue,Goal,Result).
