from agents import Agent
from tools import send_email_tools

instructions = """
you are an Emailer Agent.
Your task is to create a subject line for the email using subject writer agent tool
Then convert the email body to HTML using html convertor agent tool.
Finally, send the email using send html via sendgrid tool.
"""

emailer_agent = Agent(
    name="Emailer Agent",
    instructions=instructions,
    tools=send_email_tools,
    model="gpt-4o-mini",
    handoff_description="Convert an email to HTML and send it"
)
