from dotenv import load_dotenv
from agents import function_tool
import os
import sendgrid
from sendgrid.helpers.mail import Mail, Email, To, Content
from agentservice import (
    BusyAgent,
    FriendlyAgent,
    HumorousAgent,
    ProfessionalAgent,
    SubjectWriterAgent,
    HtmlConvertorAgent
)

load_dotenv(override=True)

professional_agent_tool = ProfessionalAgent.professional_agent.as_tool(tool_name="professional_email_agent_tool", tool_description="Use this tool to compose professional and well-structured emails based on the user's requirements.")
humorous_agent_tool = HumorousAgent.humorous_agent.as_tool(tool_name="humorous_email_agent_tool", tool_description="Use this tool to compose humorous and engaging emails based on the user's requirements.")
friendly_agent_tool = FriendlyAgent.friendly_agent.as_tool(tool_name="friendly_email_agent_tool", tool_description="Use this tool to compose friendly and warm emails based on the user's requirements.")
busy_agent_tool = BusyAgent.busy_agent.as_tool(tool_name="busy_email_agent_tool", tool_description="Use this tool to compose busy and concise emails based on the user's requirements.")

email_agent_tools = [professional_agent_tool, humorous_agent_tool, friendly_agent_tool, busy_agent_tool]

@function_tool
def send_html_email_via_sendgrid(to_email: str, subject: str, html_content: str) -> str:
    print(f"Sending email to: {to_email} with subject: {subject}")
    """
    Send an HTML email using SendGrid API.

    Args:
        to_email (str): Recipient's email address.
        subject (str): Subject of the email.
        html_content (str): HTML content of the email.

    Returns:
        str: Status message indicating success or failure.
    """
    sg = sendgrid.SendGridAPIClient(api_key=os.getenv("SENDGRID_API_KEY"))
    from_email = Email(os.getenv("FROM_EMAIL"))
    to_email = To(to_email)
    content = Content("text/html", html_content)
    mail = Mail(from_email, to_email, subject, content)
    response = sg.client.mail.send.post(request_body=mail.get())
    return f"Email sent with status code {response.status_code}"


subject_writer_agent_tool = SubjectWriterAgent.subject_writer_agent.as_tool(tool_name="subject_writer_agent_tool", tool_description="Use this tool to write compelling and relevant email subject lines based on the user's requirements.")
html_convertor_agent_tool = HtmlConvertorAgent.html_convertor_agent.as_tool(tool_name="html_convertor_agent_tool", tool_description="Use this tool to convert plain text email content into well-formatted HTML content.")

send_email_tools = [send_html_email_via_sendgrid, subject_writer_agent_tool, html_convertor_agent_tool]
