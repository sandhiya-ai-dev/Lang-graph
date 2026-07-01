import json
import os

MEMORY_FILE = "memory.json"


def save_interaction(question, report):

    if os.path.exists(MEMORY_FILE):

        with open(
            MEMORY_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            try:
                memory = json.load(f)
            except:
                memory = []

    else:

        memory = []

    memory.append(
        {
            "question": question,
            "report": report
        }
    )

    with open(
        MEMORY_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            memory,
            f,
            indent=4,
            ensure_ascii=False
        )


def load_memory():

    if not os.path.exists(
        MEMORY_FILE
    ):

        return []

    with open(
        MEMORY_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        try:
            return json.load(f)
        except:
            return []