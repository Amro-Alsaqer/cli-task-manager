from argparse import ArgumentParser
from taskconroler import TaskController


def main():
    controler = TaskController("tasks.txt")
    parser = ArgumentParser(description="Simple CLI Task Manager")
    subparsers = parser.add_subparsers()
    add_task = subparsers.add_parser("add", help="Add a new task")
    add_task.add_argument("title", type=str, help="The task title")
    remove_task = subparsers.add_parser(
        "remove", help="Remove an existing task")
    remove_task.add_argument(
        "-t", "--task", help="The task to be removed (Number)")
    remove_task.set_defaults(func=controler.remove)
    add_task.add_argument("-d", "--description",
                          help="short description of the task", default=None)
    add_task.add_argument(
        "-s", "--start_date", help="Date to begin the task ", type=str, default=None)
    add_task.add_argument("-e", "--end_date",
                          help="Date to end the task ", type=str, default=None)
    add_task.add_argument(
        "--done", help="check whether the task is done or not ", default=False)
    add_task.set_defaults(func=controler.add_task)

    check_task = subparsers.add_parser("check", help="check the given task")
    check_task.add_argument(
        "task", help="Number of the task to be done.if not specified ,last task will be removed   ", type=int)
    check_task.set_defaults(func=controler.check_task)
    list_tasks = subparsers.add_parser("list", help="List Unfinished tasks")
    list_tasks.add_argument(
        "-a", "--all", help="List all the tasks", action="store_true")
    list_tasks.set_defaults(func=controler.diplay)
    reset = subparsers.add_parser("Reset", help="Remove all tasks")
    reset.set_defaults(func=controler.reset)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
