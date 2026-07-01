from dotenv import load_dotenv
from openai import AzureOpenAI
from langsmith import traceable
import os
import json

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    azure_endpoint=os.getenv("OPENAI_API_BASE"),
    api_version="2024-12-01-preview"
)

DEPLOYMENT_NAME = "gpt-4.1-mini-154031"


# -----------------------------
# Resource Agent
# -----------------------------
@traceable
def resource_agent(data):

    findings = []

    for row in data:

        if row.get("CPU", 0) < 10:

            findings.append(
                f"{row['Resource']} is underutilized"
            )

    return {
        "agent": "resource",
        "findings": findings
    }


# -----------------------------
# Cost Agent
# -----------------------------
@traceable
def cost_agent(data):

    highest = max(
        data,
        key=lambda x: x["Cost"]
    )

    return {
        "agent": "cost",
        "findings": [
            f"Highest cost resource: {highest['Resource']}"
        ]
    }


# -----------------------------
# Security Agent
# -----------------------------
@traceable
def security_agent(data):

    risks = []

    for row in data:

        if str(
            row.get("Public", "")
        ).strip().lower() == "yes":

            risks.append(
                f"{row['Resource']} is public"
            )

    return {
        "agent": "security",
        "findings": risks
    }


# -----------------------------
# Planner Agent (LLM)
# -----------------------------
@traceable
def create_plan(question):

    try:

        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=[
                {
                    "role": "system",
                    "content": """
You are a Cloud Operations Supervisor.

Available agents:

resource_agent
cost_agent
security_agent

Rules:

If the question is about:
- security
- vulnerabilities
- public resources
- risks

Return:

{"agents":["security_agent"]}

If the question is about:
- cost
- pricing
- spending
- expensive resources

Return:

{"agents":["cost_agent"]}

If the question is about:
- resources
- utilization
- CPU
- underutilized resources

Return:

{"agents":["resource_agent"]}

If the user asks for:
- report
- audit
- assessment
- review
- analysis
- health check

Return:

{"agents":["resource_agent","cost_agent","security_agent"]}

Return ONLY valid JSON.
"""
                },
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        content = response.choices[0].message.content

        print("\nLLM Planner Output:")
        print(content)

        return json.loads(content)

    except Exception as e:

        print("\nPlanner Error:")
        print(e)

        return {
            "agents": [
                "resource_agent",
                "cost_agent",
                "security_agent"
            ]
        }


# -----------------------------
# Report Agent (LLM)
# -----------------------------
@traceable
def report_agent(results):

    try:

        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=[
                {
                    "role": "system",
                    "content": """
You are a Cloud Reporting Agent.

Generate a professional cloud assessment report.

Format:

# Cloud Report

## Executive Summary

## Resource Findings

## Cost Findings

## Security Findings

## Recommendations

## Conclusion
"""
                },
                {
                    "role": "user",
                    "content": str(results)
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:

        print("\nReport Agent Error:")
        print(e)

        report = "# Cloud Report\n\n"

        for result in results:

            report += (
                f"## {result['agent'].title()} Findings\n\n"
            )

            if result["findings"]:

                for finding in result["findings"]:

                    report += f"- {finding}\n"

            else:

                report += "- No findings\n"

            report += "\n"

        return report


# -----------------------------
# Supervisor
# -----------------------------
@traceable
def supervisor(question, data):

    plan = create_plan(question)

    print("\nExecution Plan:")
    print(plan)

    agents = plan.get(
        "agents",
        []
    )

    results = []

    if "resource_agent" in agents:

        results.append(
            resource_agent(data)
        )

    if "cost_agent" in agents:

        results.append(
            cost_agent(data)
        )

    if "security_agent" in agents:

        results.append(
            security_agent(data)
        )

    print("\nRaw Results:")
    print(results)

    return report_agent(results)