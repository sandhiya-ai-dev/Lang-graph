from typing import TypedDict

class CloudState(TypedDict):

    question: str

    data: list

    plan: dict

    results: list

    report: str

    memory: list

    agents_to_run: list

    approval: str