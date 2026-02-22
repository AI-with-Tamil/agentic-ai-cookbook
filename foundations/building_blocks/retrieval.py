from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

knowledge_base = [
    "Post-training has shifted from DPO towards Group Relative Policy Optimization (GRPO) for more efficient model alignment.",
    "Reinforcement Learning with Verifiable Rewards (RLVR) is now standard for coding and math, reducing reliance on human preference data.",
    "Recursive Self-Improvement Prompting (RSIP) allows models to generate, critique, and iteratively refine their own drafts.",
    "Uncertainty-aware alignment techniques are being used to help agentic AI recognize its own knowledge limits and errors.",
    "Chain-of-Table reasoning has emerged as a specialized post-training technique for processing complex structured data.",
    "Multimodal post-training now focuses on 'semantic reorganization' of image information to significantly reduce token consumption."
]

def retrieve_context(user_query):
    """
    Finds the most relevant facts from the knowledge base based on keyword matching.
    This is a simplified version of how search engines or 'RAG' systems find information.
    """
    
    # Step 1: Prepare the query
    # We turn the query into lowercase and split it into a list of words.
    # This ensures that 'AI' and 'ai' are treated the same way.
    search_words = user_query.lower().split()
    
    # This list will store facts that have at least one matching word.
    matching_results = []
    
    # Step 2: Search through the Knowledge Base
    for fact in knowledge_base:
        # We calculate a 'relevance score' based on how many words overlap.
        match_count = 0
        
        for word in search_words:
            # Check if the word exists inside the fact (also lowercased for matching).
            if word in fact.lower():
                match_count += 1
        
        # If the fact contains at least one word from the query, save it.
        if match_count > 0:
            # We store both the score and the fact so we can sort them later.
            matching_results.append((match_count, fact))
    
    # Step 3: Rank the results
    # We sort the list by the match_count (the first item in our tuple).
    # 'reverse=True' puts the highest scores at the very top.
    matching_results.sort(key=lambda item: item[0], reverse=True)
    
    # Step 4: Pick the best matches
    # We only want the text of the top 3 facts, not their scores.
    final_context = []
    for score, fact in matching_results[:3]:
        final_context.append(fact)
        
    return final_context

print("==================================================================")
print("---------------        Robust RAG (Retrieval)        -------------")
print("==================================================================")
while True:
    user_input = input("\nUser: ")
    
    if user_input.lower() in ["q", "exit"]: 
        print("Exiting. Goodbye!")
        break

    # 1. Retrieve the most relevant facts based on the query
    facts = retrieve_context(user_input)
    print("==================================================================")
    
    # 2. Show the user what facts were found (for transparency)
    print(f"\n[DEBUG] Found {len(facts)} relevant facts in the knowledge base:")
    
    if not facts:
        print(" - No matching facts found.")
    
    print("==================================================================")
    
    for i, fact in enumerate(facts, 1):
        print(f" {i}. {fact}")
    
    print("==================================================================")

    # 3. Combine facts into a single 'context' block for the AI
    context = "\n".join(facts)

    # 4. Create a prompt that tells the AI to use only the retrieved context
    system_prompt = (
        "Answer based ONLY on the provided [CONTEXT].\n"
        "If the answer is not in the [CONTEXT], strictly say: 'I do not have enough information.'\n\n"
        f"[CONTEXT]:\n{context or 'No facts found.'}"
    )

    # 5. Get a response from the AI
    response = client.chat.completions.create(
        model="gpt-5-nano",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]
    )
    
    # 6. Display the final answer
    print(f"\nChatbot: {response.choices[0].message.content}")
    print("==================================================================")