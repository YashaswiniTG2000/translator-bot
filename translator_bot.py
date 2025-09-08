from langchain.prompts import PromptTemplate
from langchain_ollama import ChatOllama
# 2. Create a prompt template for translation
translation_template = """
Translate the following text from {source_language} to {target_language}:

{text}
"""
# 3. Create the PromptTemplate object
prompt = PromptTemplate(
    input_variables=["source_language", "target_language", "text"],
    template=translation_template
)
# 4. Fill the prompt with a sample text
final_prompt = prompt.format(
    source_language="English",
    target_language="Kannada",
    text="I love learning new things every day."
)

print(final_prompt)
# 5. Load the Ollama model
llm = ChatOllama(model="llama3.2")

# Send the filled prompt to the model
response = llm.invoke(final_prompt)

# Print the translated text
print("Translated Text:", response.content)
