# Guide: Timeouts and Retry Logic

**Building AI-Powered Applications | Lab 8**

This guide teaches you to implement timeouts and exponential backoff retry logic to handle transient failures gracefully.

---

## Why You Need Timeouts

**Every external call can hang indefinitely.**

Real scenarios:
- API server is overloaded → takes 5 minutes to respond  
- Network connection drops mid-request → waits forever  
- Database query hits slow table → 10 minute timeout  
- LLM generation stalls → never returns  

**Without timeouts:** Your agent hangs, user waits forever, resources are wasted.  
**With timeouts:** Fail fast, retry, or show error within seconds.

---

## Types of Timeouts

### 1. Connection Timeout

```python
import requests
response = requests.get("https://api.example.com/data", timeout=2)
```

### 2. Read Timeout

```python
response = requests.get("https://api.example.com/search", timeout=(2, 10))
```

### 3. Total Timeout

```python
import signal
def timeout_handler(signum, frame): raise TimeoutError()
signal.alarm(30)
```

---

## Implementing Timeouts in Your Agent

### LLM API Timeout

```python
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=messages,
    tools=tools,
    timeout=30
)
```

---

## Why You Need Retries

Transient failures include:
- Network blips  
- Server overload (503)  
- Rate limits (429)  
- Temporary database locks  

Retry with **exponential backoff** solves this.

---

## Exponential Backoff

```
1s → 2s → 4s → 8s → ...
```

---

## Retry with Tenacity

```python
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=10))
def call_api():
    return requests.get("https://api.example.com/data").json()
```

---

## Retry Only Transient Errors

```python
@retry(
    stop=stop_after_attempt(3),
    retry=retry_if_exception_type((requests.Timeout, requests.ConnectionError))
)
```

---

## Complete Example: Tool with Timeout + Retry

```python
class SafeToolExecutor:
    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=10))
    def search_api(self, query):
        return requests.get(
            "https://api.search.com",
            params={"q": query},
            timeout=(2, 5)
        ).json()
```

---

## Integration in Agent

```python
response = self._call_llm_with_timeout(messages, timeout=30)
```

---

## Summary Checklist

- [ ] Timeouts everywhere  
- [ ] Retry with exponential backoff  
- [ ] Jitter added  
- [ ] Only transient errors retried  
- [ ] Max retry attempts set  
- [ ] Logging enabled  
- [ ] Tests written  

