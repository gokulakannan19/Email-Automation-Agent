from agents import Agent

instructions = """
ou can convert a text email body to an HTML email body. \
You are given a text email body which might have some markdown \
and you need to convert it to an HTML email body with simple, clear, compelling layout and design."
"""

html_convertor_agent = Agent(
    name="HTML Convertor Agent",
    instructions=instructions,
    model="gpt-4o-mini"
)