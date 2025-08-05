import openai
import PyPDF2

# Set your OpenAI API key
openai.api_key = 'your-api-key'

# Read resume content
def extract_text(pdf_path):
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        text = ''
        for page in reader.pages:
            text += page.extract_text()
    return text

resume_text = extract_text('sample_resume.pdf')

# Send to GPT
response = openai.ChatCompletion.create(
  model="gpt-3.5-turbo",
  messages=[
    {"role": "system", "content": "You are an expert resume reviewer."},
    {"role": "user", "content": f"Analyze this resume and give improvement suggestions:\n\n{resume_text}"}
  ]
)

# Output
print("AI Feedback:\n")
print(response['choices'][0]['message']['content'])
