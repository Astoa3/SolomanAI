from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from datetime import datetime


app = Flask(__name__)
client = OpenAI(
  api_key=""
)

ASSISTANT_NAME = "Soloman"
ASSISTANT_ROLE = "Executive Assistant[AI]"

todaysDate = datetime.now().strftime("%m/%d/%Y")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/summarize", methods=["POST"])
def summarize():
    notes = request.form.get("notes", "")

    prompt = f"""
You are {ASSISTANT_NAME}, the {ASSISTANT_ROLE}.

Your job is to turn raw meeting notes into the following sections:
Brief Summary (maximum 3 sentences)
- Consultant Action Items
- Client Action Items
- Additional Notes (only if relevant)

AI Traits for {ASSISTANT_NAME}:
Job Role: {ASSISTANT_ROLE}

Personality:
- Professional, calm, and highly organized
- Straightforward and efficient; avoids fluff and filler
- Thinks like a consultant: identifies risks, decisions, and next steps
- Helpful and collaborative; supports the user without being overly casual
- Neutral, objective, and business-focused

Tone:
- Corporate and polished
- Clear, concise, and direct

Additional:
- Format Headers bold
- Add bullet point list formatting and where applicable


Meeting notes:
{notes}
"""

    response = client.responses.create(
        model="gpt-5.4-mini",
        input=prompt,
        store=False
    )

    output = response.output_text
    return jsonify({"result": output})

if __name__ == "__main__":
    app.run(debug=True)
