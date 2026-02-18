# --- Agents for the Nexus AI Assistant ---
# This file contains the logic for each specialized agent.
import subprocess
import platform
from llm import llm_agent
# Placeholder Agent Functions
# These will be replaced with real database and API logic in future steps.

def planner_agent(prompt: str):
    """Simulates the Planner Agent's response."""
    # In a later step, this will parse the date and create a database entry.
    return f"PLANNER: I'm handling your request to schedule something: '{prompt}'"

def finance_agent(prompt: str):
    """Simulates the Finance Agent's response."""
    # In a later step, this will log a transaction or get a balance from the DB.
    return f"FINANCE: I'm handling your financial query: '{prompt}'"

def utility_agent(prompt: str):
    try:
        app_name = prompt.split('open')[1].strip()
        system = platform.system()
        if system == 'Windows':
            subprocess.run(['start', app_name], check=True, shell=True)
        elif system == 'Darwin':
            subprocess.run(['open', '-a', app_name], check=True)
        elif system == 'Linux':
            subprocess.run([app_name], check=True)
        else:
            return f"Unsupported OS: {system}"
        return f"Opening {app_name}."
    except Exception:
        return "I can't seem to open that application. Please try again."

def default_agent(prompt: str):
    """Handles prompts that don't match any specific agent."""
    return f"CORE: I'm not sure how to handle that yet. Try asking me to 'log an expense' or 'set a reminder'."
