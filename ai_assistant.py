
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai

from ticket_functions import (
    create_ticket,
    get_ticket,
    update_ticket,
    track_ticket
)

load_dotenv(Path(__file__).with_name(".env"))
import streamlit as st

api_key = os.getenv("GEMINI_API_KEY") or st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=api_key)



MODEL = "gemini-3.5-flash-lite"

INSTRUCTIONS = """
You are an AI Support Ticket Management Assistant.

Help users create, retrieve, update and track support tickets.

Rules:
1. To create a ticket, collect name, issue and priority.
2. Ask follow-up questions if any detail is missing.
3. Never create a ticket until all required details are available.
4. Priority must be Low, Medium or High.
5. For retrieving, updating or tracking, ask for ticket ID if missing.
6. Never invent ticket IDs.
7. Only confirm an action after receiving its tool result.
"""

TOOLS = [
    {
        "type": "function",
        "name": "create_ticket",
        "description": "Create a new support ticket.",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "issue": {"type": "string"},
                "priority": {
                    "type": "string",
                    "enum": ["Low", "Medium", "High"]
                }
            },
            "required": ["name", "issue", "priority"]
        }
    },
    {
        "type": "function",
        "name": "get_ticket",
        "description": "Retrieve a ticket using its ID.",
        "parameters": {
            "type": "object",
            "properties": {
                "ticket_id": {"type": "string"}
            },
            "required": ["ticket_id"]
        }
    },
    {
        "type": "function",
        "name": "track_ticket",
        "description": "Check the current status of a ticket.",
        "parameters": {
            "type": "object",
            "properties": {
                "ticket_id": {"type": "string"}
            },
            "required": ["ticket_id"]
        }
    },
    {
        "type": "function",
        "name": "update_ticket",
        "description": "Update a ticket's details or status.",
        "parameters": {
            "type": "object",
            "properties": {
                "ticket_id": {"type": "string"},
                "name": {"type": "string"},
                "issue": {"type": "string"},
                "priority": {
                    "type": "string",
                    "enum": ["Low", "Medium", "High"]
                },
                "status": {
                    "type": "string",
                    "enum": ["Open", "In Progress", "Resolved", "Closed"]
                }
            },
            "required": ["ticket_id"]
        }
    }
]


def execute_tool(name, args):

    if name == "create_ticket":
        return create_ticket(
            args["name"],
            args["issue"],
            args["priority"]
        )

    if name == "get_ticket":
        return get_ticket(args["ticket_id"]) or "Ticket not found."

    if name == "track_ticket":
        return track_ticket(args["ticket_id"]) or "Ticket not found."

    if name == "update_ticket":
        ticket_id = args["ticket_id"]
        updates = {
            key: value
            for key, value in args.items()
            if key != "ticket_id"
        }

        success = update_ticket(ticket_id, updates)

        if success:
            return get_ticket(ticket_id)

        return "Ticket not updated. Check the ticket ID and update values."

    return "Unknown function."


def chat_with_assistant(user_message, previous_response_id=None):

    interaction = client.interactions.create(
        model=MODEL,
        input=user_message,
        system_instruction=INSTRUCTIONS,
        tools=TOOLS,
        previous_interaction_id=previous_response_id
    )

    for _ in range(5):

        function_results = []

        for step in interaction.steps:

            if step.type == "function_call":

                result = execute_tool(
                    step.name,
                    step.arguments
                )

                function_results.append({
                    "type": "function_result",
                    "name": step.name,
                    "call_id": step.id,
                    "result": [{
                        "type": "text",
                        "text": json.dumps(result, default=str)
                    }]
                })

        if not function_results:
            break

        interaction = client.interactions.create(
            model=MODEL,
            input=function_results,
            tools=TOOLS,
            previous_interaction_id=interaction.id
        )

    return interaction.output_text, interaction.id
