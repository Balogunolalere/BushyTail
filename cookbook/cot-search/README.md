# Chain-of-Thought Search Example

This example demonstrates how to implement a search system with chain-of-thought reasoning using the BushyTail framework. The system breaks down complex problems into clear, logical steps and solves them systematically by leveraging web search and content scraping capabilities.

## Overview

The Chain-of-Thought (CoT) approach breaks down complex problems into clear, logical steps and solves them systematically. This example shows how to:

1. Implement a search system that can search the web for information
2. Scrape content from search results
3. Use an LLM to reason through problems step-by-step
4. Maintain context and build upon previous thoughts
5. Verify and refine solutions

## Features

- **Structured Reasoning**: Uses a structured JSON format for LLM responses to ensure consistent, logical problem-solving
- **Web Search Integration**: Integrates with Qwant search API to find relevant information
- **Content Scraping**: Automatically scrapes content from search result URLs to provide context to the LLM
- **Error Handling**: Robust error handling for network issues, parsing errors, and API failures
- **Extensible Design**: Modular components that can be customized for different use cases

## Files

- `nodes.py`: Contains the main `ChainOfThoughtNode` implementation that orchestrates the reasoning process
- `search.py`: Implements a `QwantSearch` client for web searching
- `scraper.py`: Provides web scraping capabilities with error handling and content extraction
- `utility.py`: Helper functions for LLM interaction and plan formatting
- `search_demo.py`: A demonstration script showing how to use the components with a real LLM
- `test_demo.py`: A test version that uses a mock LLM for testing without an API key

## Dependencies

Required Python packages are listed in `requirements.txt`:

```text
requests>=2.31.0
httpx>=0.27.0
beautifulsoup4>=4.12.0
PyYAML>=6.0
python-dotenv>=1.0.0
google-genai>=0.1.0
```

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set your GEMINI API key in the `.env` file:
   ```bash
   echo "GEMINI_API_KEY=your_actual_api_key_here" > .env
   ```

## Usage

### With a real LLM (requires API key)

```bash
python search_demo.py
```

This will run the system with a real problem ("what movies are coming out august 2025") and use the Gemini API for reasoning.

### Without an API key (for testing)

```bash
python test_demo.py
```

This version uses a mock LLM implementation and demonstrates that the system is working correctly without requiring an API key.

## How It Works

1. The `ChainOfThoughtNode` initializes with a problem statement and maintains context throughout the reasoning process
2. The LLM generates a structured plan with actionable steps
3. When a step requires external information, it's marked as "Search Needed" with a specific query
4. The system performs the search using the `QwantSearch` client
5. Relevant search results are scraped using the `WebScraper`
6. The LLM is called again with the updated context including search results and scraped content
7. The process continues until all steps are completed and a final answer is provided

## Architecture

The system follows a modular architecture:

- **ChainOfThoughtNode**: Main orchestrator that manages the reasoning loop
- **QwantSearch**: Handles web searches using the Qwant API
- **WebScraper**: Scrapes content from URLs with error handling
- **Utility Functions**: Handle LLM interactions and response parsing

## Customization

You can customize the behavior by modifying:

- Search parameters in `search.py` (locale, safesearch, etc.)
- Scraping parameters in `scraper.py` (timeout, retry logic, content extraction)
- Prompt construction in `nodes.py` (reasoning instructions, response format)
- The example problem in `search_demo.py` or `test_demo.py`

### Adding New Features

1. **New Search Providers**: Implement a new search client similar to `QwantSearch`
2. **Enhanced Scraping**: Modify content extraction logic in `WebScraper._extract_main_content`
3. **Advanced Reasoning**: Extend the prompt in `ChainOfThoughtNode._construct_prompt` to support new reasoning patterns
4. **Additional Verification**: Add new verification steps in the planning process

## Response Format

The LLM is instructed to respond in a structured JSON format:

```json
{
  "current_thinking": "Detailed reasoning for this step",
  "planning": [
    {
      "description": "Step description",
      "status": "Pending|Done|Verification Needed|Search Needed",
      "result": "Required if status is Done",
      "query": "Required if status is Search Needed",
      "mark": "Required if status is Verification Needed",
      "sub_steps": [...] // Optional sub-steps
    }
  ],
  "next_thought_needed": true,
  "final_answer": "Required when next_thought_needed is false"
}
```

This format ensures consistent, parseable responses that enable the multi-step reasoning process.

## Error Handling

The system includes comprehensive error handling:

- Network errors in search and scraping operations
- Response parsing errors with multiple fallback strategies
- Validation of LLM responses to ensure correct format
- Timeout and retry mechanisms for unreliable network operations

## Limitations

- Currently only supports Qwant search (easily extensible to other providers)
- Scraping may fail on JavaScript-heavy sites
- Depends on the quality and availability of the LLM
- Rate limits may apply to search APIs and LLMs