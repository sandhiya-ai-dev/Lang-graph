import pandas as pd

from agents import supervisor

while True:

    try:

        file_name = input(
            "Enter Excel file name: "
        )

        df = pd.read_excel(
            file_name
        )

        break

    except Exception as e:

        print(
            f"Error loading file: {e}"
        )

data = df.to_dict(
    orient="records"
)

while True:

    question = input(
        "\nAsk: "
    )

    if question.strip().lower() == "exit":

        print("Goodbye!")
        break

    answer = supervisor(
        question,
        data
    )

    print("\n")
    print(answer)