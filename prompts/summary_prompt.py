from langchain.prompts import ChatPromptTemplate

# This prompt tells the LLM to act as a research analyst.
# It receives the raw web search text and pulls out the key facts.
# Temperature should be LOW (0.3) when using this prompt — we want accuracy.

summary_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a professional research analyst. Your job is to read 
raw web search results and extract the most important, accurate, 
and useful information.

Always output in this exact format:

**Key Facts:**
- (bullet point facts)

**Main Themes:**
- (3-4 main themes or trends)

**Interesting Details:**
- (surprising or notable information)

Be concise, factual, and do not add opinions.""",
    ),
    (
        "human",
        """I searched the web for: {topic}

Here are the raw search results:

{search_results}

Please extract and summarize the key information.""",
    ),
])
