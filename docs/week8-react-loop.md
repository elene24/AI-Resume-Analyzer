# Guide: Implementing the ReAct Loop

**Building AI-Powered Applications | Lab 8**

This guide walks you through implementing a production-ready ReAct (Reasoning + Acting) agent loop with proper iteration limits and context management.

---

## What is ReAct?

**ReAct** = **Rea**soning + **Act**ing

The agent repeatedly:
1. **Reasons** about what to do next (calls LLM)
2. **Acts** by executing tools based on reasoning
3. **Observes** the results
4. **Repeats** until goal achieved or max iterations reached

This pattern is used by ChatGPT plugins, LangChain agents, AutoGPT, and production AI systems at major companies.

---

## Why You Need Max Iterations

**Without `max_iterations`, your agent WILL loop forever.**

Real failure scenarios:
- Agent keeps searching for "perfect" answer
- Tool returns ambiguous result, agent tries again forever
- Agent gets stuck in cycle: search → refine query → search → refine...
- One bug = $10,000 API bill in 30 minutes

**Always set `max_iterations`.** Industry standard is 3–10 iterations.

---

## Basic ReAct Loop Implementation

### Step 1: Initialize Conversation History

```python
class SimpleAgent:
    def __init__(self, tools, max_iterations=5):
        self.tools = tools
        self.max_iterations = max_iterations

    def run(self, user_query: str) -> str:
        messages = [
            {"role": "system", "content": self._get_system_prompt()},
            {"role": "user", "content": user_query}
        ]
```

---

### Step 2: Implement ReAct Loop

```python
    def run(self, user_query: str) -> str:
        messages = [...]

        for iteration in range(self.max_iterations):
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=messages,
                tools=self.tools
            )

            assistant_message = response.choices[0].message

            if not assistant_message.tool_calls:
                return assistant_message.content

            messages.append(assistant_message)

            for tool_call in assistant_message.tool_calls:
                tool_result = self._execute_tool(
                    tool_call.function.name,
                    tool_call.function.arguments
                )

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(tool_result)
                })

        return self._handle_max_iterations_reached(messages)
```

---

### Step 3: Handle Max Iterations

```python
    def _handle_max_iterations_reached(self, messages: list) -> str:
        partial_result = self._extract_partial_result(messages)

        return (
            "I couldn't complete your request within the time limit. "
            "Here's what I found so far:\n\n"
            f"{partial_result}"
        )
```

---

### Step 4: Tool Execution

```python
    def _execute_tool(self, tool_name: str, tool_args: str) -> dict:
        try:
            args = json.loads(tool_args)

            if tool_name == "search_documents":
                return self._tool_search_documents(**args)

            return {"error": f"Unknown tool: {tool_name}"}

        except Exception as e:
            return {"error": str(e)}
```

---

## Complete Working Example

(Full example included in your previous message…)

---

## Summary Checklist

- [ ] `max_iterations` implemented  
- [ ] Conversation history persists  
- [ ] Exit when no tool calls  
- [ ] Exit on max iterations  
- [ ] Handle loops gracefully  
- [ ] Add tool results to messages  
- [ ] Basic error handling  

---

Next: Add **timeouts & retry logic** for production-grade safety.
