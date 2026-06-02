def load_persona_prompt(path="prompts/geoffrey_hinton.txt"):
    with open(path, "r", encoding="utf-8") as file:
        return file.read()

def build_conversation(persona_prompt, context, messages):
    conversation = f"""

{persona_prompt}

Use the following retrieved context from Geoffrey Hinton's
papers, lectures, and interviews to answer accurately.

Retrieved Context:
{context}

"""

    for role, msg in messages:
        if role == "user":
            conversation += f"User: {msg}\n"
        else:
            conversation += f"Geoffrey Hinton: {msg}\n"

    conversation += "\nGeoffrey Hinton:"

    return conversation