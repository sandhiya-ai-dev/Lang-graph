from memory import (
    load_memory,
    save_interaction
)

from agents import (
    create_plan,
    resource_agent,
    cost_agent,
    security_agent,
    report_agent
)


# -----------------------------
# Memory Node
# -----------------------------
def memory_node(state):

    state["memory"] = load_memory()

    print("\n========== MEMORY ==========")
    print(f"Previous Reports: {len(state['memory'])}")

    return state


# -----------------------------
# Planner Node
# -----------------------------
def planner_node(state):

    print("\n========== QUESTION ==========")
    print(state["question"])

    state["plan"] = create_plan(
        state["question"]
    )

    state["agents_to_run"] = (
        state["plan"].get(
            "agents",
            []
        )
    )

    print("\n========== PLAN ==========")
    print(state["plan"])

    return state


# -----------------------------
# Human Approval Node
# -----------------------------
def approval_node(state):

    print("\n========== APPROVAL ==========")
    print(state["approval"])

    return state


# -----------------------------
# Approval Router
# -----------------------------
def route_after_approval(state):

    if state["approval"].lower() == "yes":
        return "approved"

    return "rejected"


# -----------------------------
# Parallel Agent Node
# -----------------------------
def parallel_agents_node(state):

    results = []

    agents = state["plan"].get(
        "agents",
        []
    )

    print("\n========== SELECTED AGENTS ==========")
    print(agents)

    print("\n========== DATA RECEIVED ==========")
    print(state["data"])

    if "resource_agent" in agents:

        resource_result = resource_agent(
            state["data"]
        )

        print("\nRESOURCE RESULT:")
        print(resource_result)

        results.append(
            resource_result
        )

    if "cost_agent" in agents:

        cost_result = cost_agent(
            state["data"]
        )

        print("\nCOST RESULT:")
        print(cost_result)

        results.append(
            cost_result
        )

    if "security_agent" in agents:

        security_result = security_agent(
            state["data"]
        )

        print("\nSECURITY RESULT:")
        print(security_result)

        results.append(
            security_result
        )

    state["results"] = results

    print("\n========== FINAL RESULTS ==========")
    print(results)

    return state


# -----------------------------
# Report Node
# -----------------------------
def report_node(state):

    if state["approval"].lower() == "no":

        state["report"] = (
            "Execution cancelled by user."
        )

        return state

    print("\n========== REPORT INPUT ==========")
    print(state["results"])

    report = report_agent(
        state["results"]
    )

    state["report"] = report

    save_interaction(
        state["question"],
        report
    )

    print("\nReport Saved To Memory")

    return state