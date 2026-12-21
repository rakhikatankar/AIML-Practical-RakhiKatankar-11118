edge(a,b).
edge(a,c).
edge(b,d).
edge(b,e).
edge(c,f).
edge(e,g).

dfs(Start,Goal,Path) :-
    dfs_path(Start,Goal,[Start],Path).

dfs_path(Goal,Goal,Visited,Visited).

dfs_path(Start,Goal,Visited,Path) :-
    edge(Start,Next),
    \+ member(Next,Visited),
    dfs_path(Next,Goal,[Next|Visited],Path).
