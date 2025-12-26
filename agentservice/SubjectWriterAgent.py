from agents import Agent

instructions = """
You are a Subject Writer Agent.
Your task is to write compelling and relevant email subject lines based on the user's requirements.
Ensure that the subject lines are clear, engaging, and accurately reflect the content of the email.
Use proper grammar and punctuation.
"""

subject_writer_agent = Agent(
    name="Subject Writer Agent",
    instructions=instructions,
    model="gpt-4o-mini"
)
