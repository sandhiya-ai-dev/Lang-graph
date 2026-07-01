import gradio as gr
import pandas as pd

from graph import graph


def analyze_cloud(file, question, approval):

    try:

        if file is None:
            return "Please upload an Excel file."

        # Read uploaded Excel
        df = pd.read_excel(file)

        data = df.to_dict(
            orient="records"
        )

        initial_state = {
            "question": question,
            "data": data,
            "plan": {},
            "results": [],
            "report": "",
            "memory": [],
            "agents_to_run": [],
            "approval": approval
        }

        result = graph.invoke(
            initial_state
        )

        print("\nGRAPH RESULT:")
        print(result)

        return result.get(
            "report",
            "No report generated."
        )

    except Exception as e:

        print("\nERROR:")
        print(e)

        return f"Error: {str(e)}"


with gr.Blocks(
    theme=gr.themes.Soft()
) as demo:

    gr.Markdown("""
# ☁️ CloudWise AI Supervisor

### AI-Powered Cloud Cost, Resource & Security Analysis
""")

    with gr.Row():

        with gr.Column(scale=1):

            file_input = gr.File(
                label="📁 Upload Excel File"
            )

            question_input = gr.Textbox(
                label="💬 Ask Cloud Question",
                placeholder="Give me a complete cloud health report"
            )

            gr.Examples(
                examples=[
                    ["Give me a complete cloud health report"],
                    ["Show security issues"],
                    ["Which resource has highest cost?"],
                    ["Show underutilized resources"]
                ],
                inputs=question_input
            )

            approval_input = gr.Radio(
                choices=["yes", "no"],
                value="yes",
                label="✅ Approve Execution"
            )

            submit_btn = gr.Button(
                "🚀 Analyze Cloud Environment"
            )

        with gr.Column(scale=2):

            output = gr.Textbox(
                label="📊 Cloud Assessment Report",
                lines=30
            )

    submit_btn.click(
        fn=analyze_cloud,
        inputs=[
            file_input,
            question_input,
            approval_input
        ],
        outputs=output
    )

demo.launch(
    inbrowser=True
)