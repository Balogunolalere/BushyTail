import asyncio
import os
from bushytail import Flow, Params
from nodes import ChainOfThoughtNode
from search import QwantSearch

# Mock function to simulate LLM response without requiring an API key
def mock_call_llm(prompt: str) -> dict:
    """
    Mock function to simulate LLM response for testing purposes.
    """
    # This is a simplified mock response that follows the expected structure
    return {
        "current_thinking": "I need to search for DC Comics releases in August 2025.",
        "planning": [
            {
                "description": "Search for DC Comics releases in August 2025",
                "status": "Search Needed",
                "query": "DC Comics releases August 2025"
            }
        ],
        "next_thought_needed": False,
        "final_answer": "This is a mock response. In a real implementation, I would search for DC Comics releases in August 2025."
    }

# Patch the utility function to use our mock
import utility
utility.call_llm = mock_call_llm

async def main():
    """
    Run the Chain of Thought flow with a sample problem that requires search and scraping.
    This version uses a mock LLM for testing without an API key.
    """
    print("Running Chain of Thought example with mock LLM...")
    
    # Create a Qwant search client
    search_client = QwantSearch()
    
    # Create the Chain of Thought node with search and scraping integration
    cot_node = ChainOfThoughtNode(search_client, max_scraped_urls=3)
    
    # Create a flow with the node
    flow = Flow(cot_node)
    
    # Set up a self-loop: continue -> cot_node
    flow.edge("continue", cot_node)
    
    # Define a problem that would benefit from search and scraping
    problem = """
    What comics from DC are coming out August 2025?
    """
    
    # Create parameters with the problem
    params = Params({"problem": problem})
    
    # Run the flow
    print("Starting Chain of Thought reasoning with search and scraping capabilities...")
    try:
        result = await flow.run({}, params)
        print("\nFlow completed.")
        print(f"Final result: {result}")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("This might be expected if you don't have a valid API key.")
        print("The important part is that the environment is set up correctly.")

if __name__ == "__main__":
    asyncio.run(main())