from langchain_core.prompts import PromptTemplate
template =  PromptTemplate(
    template= """

You are an expert business communication assistant.

Write a professional email using the following details.

Receiver Name:
{receiver}

Receiver Designation:
{designation}

Company:
{company}

Purpose:
{purpose}

Tone:
{tone}

Length:
{length}

Sender:
{sender}

Extra Instructions:
{extra}

Rules:

1. Create an appropriate subject line.

2. Begin with a suitable greeting.

3. Write a well-structured email.

4. Maintain the requested tone.

5. Keep the email length as requested.

6. End professionally.

7. Add sender name at the end.

8. Never invent information not provided.

Generate only the email.
""", input_variables=[
    "receiver",
    "designation",
    "company",
    "purpose",
    "tone",
    "length",
    "sender",
    "extra"
]
)
template.save('email_template.json')