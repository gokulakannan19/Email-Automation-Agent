from agents import Agent
from agentservice import EmailerAgent
from tools import email_agent_tools


handoffs = [EmailerAgent.emailer_agent]

instructions = """
Follow these steps carefully:
1. Generate Drafts: Use respective agents to generate the draft accrording to the user prompt.

Use professional agent tool to generate a professional email draft.
Use friendly agent tool to generate a friendly email draft.
Use busy agent tool to generate a short and concise email draft.

Do not proceed until all three drafts are ready.
 
2. Evaluate and Select: Review the drafts and choose the single best email using your judgment of which one is most effective.
Get satisfied with the first result cycle itself, don't generate multiple drafts
 
3. Handoff for Sending: Pass ONLY the winning email draft to the 'Email Manager' agent. The Email Manager will take care of formatting and sending.
 
Crucial Rules:
- You must use the email agent tools to generate the drafts — do not write them yourself.
- You must hand off exactly ONE email to the Email Manager — never more than one.
"""


manager_agent = Agent(
    name="Email Manager Agent",
    instructions=instructions,
    model="gpt-4o-mini",
    tools=email_agent_tools,
    handoffs=handoffs
)

