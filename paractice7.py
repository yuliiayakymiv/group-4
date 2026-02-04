from practice import _tasks, Task


def get_all_tasks() -> list[Task]:
    """
    Return a copy of all tasks.

    Returns:
        list[Task]: A copy of the task list (not the original)

    Example:
        >>> tasks = get_all_tasks()
        >>> len(tasks)
        3
    """
    return list(_tasks)
