import OpenAI from "openai";

const client = new OpenAI();
export function preview(cms, slug) {
  client.responses.create({ model: "gpt-4o-mini", input: "Hello" });
  return cms.generateContent({ contents: slug });
}
