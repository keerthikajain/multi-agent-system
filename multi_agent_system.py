from typing import TypedDict
from langgraph.graph import StateGraph

# Define shared state
class State(TypedDict):
    input: str
    analysis: str
    plan: str
    resources: str
    final_output: str


# Agent 1: Input Analyzer
def analyze_input(state: State):
    user_input = state["input"]

    analysis = f"""
    Goal: Study preparation
    Details: {user_input}
    Duration: Extracted from input
    """

    return {"analysis": analysis}


# Agent 2: Planner
def create_plan(state: State):
    plan = f"""
    Day 1-2: Basics of Python (syntax, variables)
    Day 3-4: Data structures (lists, tuples, dictionaries)
    Day 5: Functions and modules
    Day 6: Practice problems
    Day 7: Revision and mock test
    """

    return {"plan": plan}


# Agent 3: Resource Finder
def suggest_resources(state: State):
    resources = """
    - YouTube: Python full course
    - Practice: HackerRank, LeetCode
    - Notes: W3Schools Python
    """

    return {"resources": resources}


# Agent 4: Reviewer
def review_plan(state: State):
    final_output = f"""
    FINAL STUDY PLAN

    {state['plan']}

    RESOURCES:
    {state['resources']}

    TIP:
    Stay consistent and revise daily.
    """

    return {"final_output": final_output}


def main():
    user_input = input("Enter your study goal: ")

    state = {"input": user_input}

    graph = StateGraph(State)

    graph.add_node("analyze", analyze_input)
    graph.add_node("plan", create_plan)
    graph.add_node("resources", suggest_resources)
    graph.add_node("review", review_plan)

    graph.set_entry_point("analyze")

    graph.add_edge("analyze", "plan")
    graph.add_edge("plan", "resources")
    graph.add_edge("resources", "review")

    app = graph.compile()

    result = app.invoke(state)

    print("\nFINAL OUTPUT:\n")
    print(result["final_output"])


if __name__ == "__main__":
    main()