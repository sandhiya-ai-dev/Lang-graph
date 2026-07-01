from langgraph.graph import (
    StateGraph,
    START,
    END
)

from graph_state import CloudState

from graph_nodes import (
    memory_node,
    planner_node,
    approval_node,
    route_after_approval,
    parallel_agents_node,
    report_node
)

# Create Graph
builder = StateGraph(
    CloudState
)

# -----------------------------
# Nodes
# -----------------------------
builder.add_node(
    "memory",
    memory_node
)

builder.add_node(
    "planner",
    planner_node
)

builder.add_node(
    "approval",
    approval_node
)

builder.add_node(
    "parallel_agents",
    parallel_agents_node
)

builder.add_node(
    "report",
    report_node
)

# -----------------------------
# Flow
# -----------------------------
builder.add_edge(
    START,
    "memory"
)

builder.add_edge(
    "memory",
    "planner"
)

builder.add_edge(
    "planner",
    "approval"
)

# -----------------------------
# Approval Routing
# -----------------------------
builder.add_conditional_edges(
    "approval",
    route_after_approval,
    {
        "approved": "parallel_agents",
        "rejected": "report"
    }
)

# -----------------------------
# Agent Flow
# -----------------------------
builder.add_edge(
    "parallel_agents",
    "report"
)

# -----------------------------
# End
# -----------------------------
builder.add_edge(
    "report",
    END
)

# Compile Graph
graph = builder.compile()