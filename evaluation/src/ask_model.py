import json
import re

EFFORT = "high"
MAX_TOKENS = 16000
ENV = "../rag/.env"


def load_api_key():
    with open(ENV) as f:
        for line in f:
            name, _, value = line.strip().partition("=")

            if name == "ANTHROPIC_API_KEY":
                return value


def read_prompt(path):
    with open(path) as f:
        return f.read()


def squash(text):
    return re.sub(r"\s+", " ", text).strip()


def title(chunk):
    return " / ".join(part for part in [chunk["chapter"], chunk["heading"]] if part)


def section_block(chunk):
    lines = [f"## {chunk['id']}", f"Document: {chunk['document']}"]

    if chunk["chapter"]:
        lines.append(f"Chapter: {chunk['chapter']}")

    lines += [
        f"Heading: {chunk['heading']}",
        f"Page: {chunk['page']}",
        f"Text: {chunk['text']}",
    ]

    return "\n".join(lines)


def ask(client, model, system, message, schema, usage, effort=EFFORT):
    response = client.messages.create(
        model=model,
        max_tokens=MAX_TOKENS,
        system=system,
        messages=[{"role": "user", "content": message}],
        output_config={
            "effort": effort,
            "format": {"type": "json_schema", "schema": schema},
        },
    )

    for field in usage[model]:
        usage[model][field] += getattr(response.usage, field) or 0

    if response.stop_reason != "end_turn":
        print(f"  no answer from {model}: {response.stop_reason}")
        return None

    return json.loads(next(b.text for b in response.content if b.type == "text"))
