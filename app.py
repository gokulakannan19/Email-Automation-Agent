from agents import Runner, trace, gen_trace_id
from dotenv import load_dotenv
from agentservice.ManagerAgent import manager_agent
import gradio as gr


load_dotenv(override=True)


class EmailAgent:
    async def run(self, query: str):
        """ Run the email automation agent"""
        trace_id = gen_trace_id()
        with trace("Email automation trace", trace_id=trace_id):
            print(f"View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}")
            yield f"View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}"
            print("Initializing email automation agent...")
            yield "Initializing email automation agent..."
            result = await self.start_email_agent(query)
            print("Email automation agent completed.")
            yield "Email automation agent completed."
            yield result
    

    async def start_email_agent(self, query: str):
        """ Start the email automation agent """
        result = await Runner.run(
            manager_agent,
            f"User Prompt: {query}",
        )
        print("Email automation complete.")
        print(f"Final Output: {result.final_output}")
        return result.final_output


async def send_email_interface(to_email, content):
    # Placeholder function to simulate sending an email
    email_agent = EmailAgent()
    content += f"\n\nPlease send this email to: {to_email}"
    async for chunk in email_agent.run(content):
        print(f"Chunk: {chunk}")
        yield chunk


with gr.Blocks() as demo:
    gr.Markdown("# Email Automation Agent")

    gr.Markdown("""
    This Email Automation Agent helps you compose and send emails in various tones such as humorous, professional, friendly, or busy.
    Simply provide the recipient's email and the content you want to include, and the agent will take care of the rest!
    """)

    with gr.Row():
        to_email = gr.Textbox(label="To Email")
    content = gr.Textbox(label="Prompt", lines=4)
    
    send_button = gr.Button("Send Email")

    # i need the output to be a line-by-line streaming output
    output = gr.Textbox(label="Output", lines=1)
    

    send_button.click(
        fn=send_email_interface,
        inputs=[to_email, content],
        outputs=output,
    )

demo.launch()