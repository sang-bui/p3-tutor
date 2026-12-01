# Research notes: lesson 0001, context and memory (O3)

All quotes were returned by fetches made this session (2026-11-30). Link only these URLs.
PRIMARY SOURCE: S1.

## S1 (primary) Effective context engineering for AI agents
https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Context: "Context refers to the set of tokens included when sampling from a large-language model (LLM)."
- Context engineering: "Context engineering refers to the set of strategies for curating and maintaining the optimal set of tokens (information) during LLM inference"
- Finite: "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
- Context rot: "as the number of tokens in the context window increases, the model's ability to accurately recall information from that context decreases."
- Compaction: "Compaction is the practice of taking a conversation nearing the context window limit, summarizing its contents" (and starting a new context with the summary)
- Compaction risk: "overly aggressive compaction can result in the loss of subtle but critical context"
- Tool result clearing: "One of the safest lightest touch forms of compaction is tool result clearing"
- Notes: "Structured note-taking, or agentic memory, is a technique where the agent regularly writes notes persisted to memory outside of the context window."
- Notes after reset: "After context resets, the agent reads its own notes and continues multi-hour training sequences or dungeon explorations."
- Across sessions (said of a memory tool): "This allows agents to build up knowledge bases over time, maintain project state across sessions"
- Just-in-time retrieval: "Rather than pre-processing all relevant data up front, agents built with the \"just in time\" approach" (keep lightweight references and load data at run time with tools)
- Trade-off: "Of course, there's a trade-off: runtime exploration is slower than retrieving pre-computed data."
- Risk: "Without proper guidance, an agent can waste context by misusing tools, chasing dead-ends"
- Hybrid: "the most effective agents might employ a hybrid strategy, retrieving some data up front for speed"

## S2 Context windows (docs)
https://platform.claude.com/docs/en/build-with-claude/context-windows
- Definition: "The \"context window\" refers to all the text a language model can reference when generating a response, including the response itself."
- Counts: "Everything in the request counts toward the context window: the system prompt, every message in `messages`", including tool results, images, documents and tool definitions.
- Output counts: "The output Claude generates for the turn, including its extended thinking, counts too."
- Growth: "each user message and assistant response accumulates within the context window, and previous turns are preserved completely."
- Over the limit: input too long gives an error, "prompt is too long" (400 invalid_request_error). This is that provider's API behaviour; say "for example".
- If generation reaches the limit (newer models of that provider) it stops early.
- Context rot: "As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*."
- Caching: prompt caching "changes what you pay for those tokens, not whether they count."

## S3 Using the Messages API
https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- "By default, the Messages API is stateless, so you send the full conversation history with each request."
- "To continue a conversation, add the response's `content` to `messages` as an `assistant` message."
- Caveat: "With message threads, in beta, the API can keep the conversation, so that each later request sends only the new messages." So: some services can store history for you; stored history is still input to the model and still takes window space (S2). Do not claim every API is stateless.

## S4 Glossary
https://platform.claude.com/docs/en/about-claude/glossary
- "Tokens are the smallest individual units of a language model, and can correspond to words, subwords, characters" (more)

## S5 Pricing
https://platform.claude.com/docs/en/about-claude/pricing
- Prices are listed per "MTok": "MTok: Million tokens." with separate "Base input tokens" and "Output tokens" columns.
- "Tool use requests are priced based on: 1. The total number of input tokens sent to the model (including in the `tools` parameter). 2. The number of output tokens generated."
- Extra tool tokens include tool names, descriptions and schemas, and tool_use and tool_result blocks.
- Caching exists and changes the price of repeated input: "Cache read tokens are charged when a subsequent request retrieves the cached content."
- Do NOT quote real prices. Any price or token count in an example must be labelled invented.

## S6 LangChain memory overview
https://docs.langchain.com/oss/python/concepts/memory
- "Short-term memory, or thread-scoped memory, tracks the ongoing conversation by maintaining message history within a session."
- "State is persisted to a database using a checkpointer so the thread can be resumed at any time."
- "Long-term memory stores user-specific or application-level data across sessions and is shared across conversational threads."
- "A full history may not fit inside an LLM's context window, resulting in an irrecoverable error."
- "Even if your LLM supports the full context length, most LLMs still perform poorly over long contexts."
- "They get \"distracted\" by stale or off-topic content, all while suffering from slower response times and higher costs."
- "many applications can benefit from using techniques to manually remove or forget stale information."
- Writing memories during the request: "the process of reasoning about what to save to memory can impact agent latency." In the background: "infrequent updates may leave other threads without new context."
- Note: short-term memory is a framework's term; saving it to a database does not put it in the model by itself.

## S7 Contextual Retrieval (retrieval basics)
https://www.anthropic.com/engineering/contextual-retrieval
- RAG: "RAG is a method that retrieves relevant information from a knowledge base and appends it to the user's prompt"
- Small base: "If your knowledge base is smaller than 200,000 tokens (about 500 pages of material)" ... "you can just include the entire knowledge base in the prompt". This is that article's advice (from 2024); it is about fitting and quality with caching, and resending a whole manual still costs input tokens on each call.
- Chunking: "Break down the knowledge base (the \"corpus\" of documents) into smaller chunks of text", "usually no more than a few hundred tokens"
- Embeddings: "Use an embedding model to convert these chunks into vector embeddings that encode meaning"
- "Then, the most relevant chunks are added to the prompt sent to the generative model."
- Keyword search: "BM25 (Best Matching 25) is a ranking function that uses lexical matching to find precise word or phrase matches."
- "While embedding models excel at capturing semantic relationships, they can miss crucial exact matches." Example: query "Error code TS-999".
- Chunks lose context: a chunk "The company's revenue grew by 3% over the previous quarter." ... "this chunk on its own doesn't specify which company it's referring to or the relevant time period"
- Number of chunks: "Adding more chunks into the context window increases the chances that you include the relevant information." but "more information can be distracting for models so there's a limit to this."

## Inferences allowed (follow from the above; present as design reasoning, not as quotes)
- With a stateless API, anything the model should "remember" must be put into the input of a later call by the program. Saving something to a file or database alone does not make the model see it.
- The model does not remember earlier sessions by itself (calls do not change what it learned in training: this lesson need not discuss training).
- Retrieval and notes both work the same way: store outside the window, bring a small relevant piece in.
- Facts that change or have a system of record (bookings, training status) are better looked up from that system at the time than copied from an old note. This is a design recommendation, say so.

## Community
- LangChain forum: https://forum.langchain.com/categories (has a category for discussing building agentic applications, "Talking Shop")
- DeepLearning.AI Agentic AI category: https://community.deeplearning.ai/t/about-the-agentic-ai-category/880216 (seen in search only)
