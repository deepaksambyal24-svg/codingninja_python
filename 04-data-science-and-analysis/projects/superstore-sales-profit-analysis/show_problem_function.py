
from dictionary_problem import problems
def show_problem(problem_no, sub_no=None, sub_task=None):
    problem = problems[problem_no]

    print("\n" * 3)
    print("*" * 80)

    print(f"PROBLEM {problem_no}: {problem['title']}")

    print("*" * 80)

    tasks = problem["tasks"]

    # Problem 11 has nested sections
    if problem_no == 11:

        if sub_no is None:
            for key, section in tasks.items():

                print(f"\n{key.upper()}. {section['section']}")

                for task, description in section["subtasks"].items():
                    print(f"   {task}. {description}")

        else:
            section = tasks[sub_no]

            print(f"\n{section['section']}")

            if sub_task is None:
                for task, description in section["subtasks"].items():
                    print(f"{task}. {description}")
            else:
                print(section["subtasks"][sub_task])

    else:

        if sub_no is None:
            for key, description in tasks.items():
                print(f"\n{sub_no or key}. {description}")

        else:
            print(f"\n{sub_no}. {tasks[sub_no]}")

    print("\n" + "*" * 80)
    print("\n")