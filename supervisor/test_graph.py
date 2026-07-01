import pandas as pd

from graph import graph
file_name = input(
    "Enter Excel file name (example: resources.xlsx): "
)


df = pd.read_excel(
    file_name
)
data = df.to_dict(
    orient="records"
)

# Ask user question
question = input(
    "\nAsk your cloud question: "
)

initial_state = {
    "question": question,
    "data": data,
    "plan": {},
    "results": [],
    "report": "",
    "memory": [],
    "agents_to_run": [],
    "approval": ""
}

result = graph.invoke(
    initial_state
)

print("\nFINAL REPORT:\n")
print(result["report"])