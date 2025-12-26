import gradio as gr


async def send_email_interface(to_email, content):
    # Placeholder function to simulate sending an email
    return f"Email sent to {to_email} and content '{content}'" 



with gr.Blocks() as demo:
    gr.Markdown("# Email Automation Agent")
    with gr.Row():
        to_email = gr.Textbox(label="To Email")
    content = gr.Textbox(label="Prompt", lines=4)
    send_button = gr.Button("Send Email")

    send_button.click(
        fn=send_email_interface,
        inputs=[to_email, content],
    )


demo.launch()