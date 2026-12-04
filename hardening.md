## 1. Polish pass

| #   | Edge case                                                                                                                                                      | How I tested it                                                                                      | Before (what actually happened)                                                                                                | After                                                                                                                          |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| 1   | Empty or whitespace-only question                                                                                                                              | sent body {"question": " "} {"detail":"Please send a question as a non-empty string."'               |                                                                                                                                |                                                                                                                                |
| 2   | A very long question (paste ~20,000 characters)                                                                                                                | sent body {"question": "drill " \* 4000} {"detail":"Please keep your question under 500 characters." |                                                                                                                                |
| 3   | `question` missing from the request body, or not a string                                                                                                      | sent body'{Can I borrow a saw? }'                                                                    | {"detail":"Bad request"                                                                                                        |                                                                                                                                |
| 4   | Out-of-scope question ("what's the weather in Leeds?")                                                                                                         |                                                                                                      | '{"question": "what is the weather in Leeds?"}'                                                                                | I don't have information about that in the Tool Library's records. Try asking about a specific tool, or check with a volunteer |
| 5   | A question in another language ("¿Está disponible el taladro?")                                                                                                | '{"question": "Está disponible el taladro?"}'                                                        | I don't have information about that in the Tool Library's records. Try asking about a specific tool, or check with a volunteer |                                                                                                                                |
| 6   | `lookup_tool` asked for a tool that doesn't exist (id 999): check the log for a call; if the model never makes one, call `lookup_tool(999)` directly in Python | '{"question": "Can you look up the tool id 999 "}'                                                   | I couldn't find any tool with id 999 in the library's records.                                                                 |                                                                                                                                |
| 7   | A question about several tools at once ("Are the drill, the saw and the ladder available right now?")                                                          | {"question": "Are the drill, the saw and the ladder available right now?"}'                          | Malphormed reply error 502                                                                                                     | Yes, all three tools are available right now:                                                                                  |

- **Cordless Drill** – available now (loan period: 7 days)
- **Hand Saw** – available now (loan period: 14 days)
- **Extendable Ladder** – available now (loan period: 7 days) |
  | 8 | LLM API unavailable (temporarily break `LLM_API_KEY` in `.env`) | | | |
  | 9 | Server stopped halfway through a streamed answer | | | |
  | 10 | Clicking Send twice quickly, or sending while still streaming | | | |

## 2. OWASP findings

## 3. Fix log

## 4. Production-trust statement

## 5. Demo plan
