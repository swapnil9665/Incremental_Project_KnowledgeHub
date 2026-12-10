from src.rag.chain import ask_question

result = ask_question(
    "What is the difference between comprehensive motor insurance and third-party-only motor insurance?"
)

print("\nANSWER:")
print(result["answer"])

print("\nCITATIONS:")
for citation in result["citations"]:
    print(citation)