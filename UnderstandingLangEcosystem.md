# Understanding The Lang Ecosystem

## What is The Lang Ecosystem?

**LangChain**:

- This is the basic toolbox used to talk to the different AI models from the different providers, I can use it to make tools that the model can call as well.
  I can create a working agent in a few lines of code using create_agent.

**LangGraph**:

- is the actual engine of the Lang Ecosystem. I can describe and structure my program as a graph ( a shared state, nodes (creating python functions that change the state)
  and edges (essentially which nodes runs next after the previous one completes)). The engine LangGraph adds memory, as well as pause and resume and streaming. This helps when creating
  agent loops that will persist to complete specific tasks. From creating an agent that manages emails or checks and updates financial docs or maybe even a research assistant, there are
  a lot of different way to use LangGraph to create an autonomous agent for whatever use case.

**LangSmith**:

- is the dashboard that helps record every step the agent makes called **_tracing_** this helps with creating **_evals_** so that you can better adjust the agents performance I can host it as well.

## Exercises I Started
