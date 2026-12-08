from documents.services.extract import extract_text
text=extract_text("/home/surya/coding/simplerag/RAG_From_Scratch_to_Mastery.pdf")
print(text)
print("Total characters:", len(text))