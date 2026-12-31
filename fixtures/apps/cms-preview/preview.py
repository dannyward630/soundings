from openai import OpenAI

client = OpenAI()

def preview(pages, slug):
    client.responses.create(model="gpt-4o-mini", input="Hello")
    return pages.generate_content(contents=slug)
