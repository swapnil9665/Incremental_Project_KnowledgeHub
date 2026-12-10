# from src.rag.chain import ask_question

# result = ask_question(
#     "What is the difference between comprehensive motor insurance and third-party-only motor insurance?"
# )

# print("\nANSWER:")
# print(result["answer"])

# print("\nCITATIONS:")
# for citation in result["citations"]:
#     print(citation)

# day one 


# from src.rag.chain import ask_question

# # First question
# result1 = ask_question(
#     "Does my policy cover accidental damage?",
#     "test_chain"
# )

# print("\nFirst Question:")
# print(result1)

# # Follow-up question
# result2 = ask_question(
#     "What about theft?",
#     "test_chain"
# )

# print("\nFollow-up Question:")
# print(result2)
from src.agents.gemini_tool_agent import ask_agent

session_id = "conversation_test"

print(ask_agent("My claim ID is CLM-1001", session_id))

print(ask_agent("Can you check its details?", session_id))