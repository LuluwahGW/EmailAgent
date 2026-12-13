from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()


response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{
        "role": "system",
        "content": "You are reading email, summarize the main points., and base them on urgency and importance. Provide a summary of the email in 3-5 bullet points."

    }, {
        "role": "user",
        "content": "From: hr@sas.com Subject: Interview invitation Hi Luluwah, please choose an interview slot before Thursday."


    }]
    )

print("Heres the system message \n"+response.choices[0].message.content)


print("Heres the user message \n"+response.choices[0].message.content)