_history: list[dict] = []


def append_user(content: str) -> None:
    _history.append({"role": "user", "content": content})


def append_assistant(content: str) -> None:
    _history.append({"role": "assistant", "content": content})


def get_history() -> list[dict]:
    return list(_history)


def clear() -> None:
    _history.clear()
