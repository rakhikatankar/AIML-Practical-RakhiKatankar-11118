interest(rahul, ai).
interest(priya, python).

course(ai, machine_learning).
course(ai, robotics).
course(python, data_science).
course(python, web_development).

recommend(Student, Course) :-
    interest(Student, Subject),
    course(Subject, Course).
