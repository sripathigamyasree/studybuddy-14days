Day 03 - Pick the Right Model for Your Agent

What I Learned
- Open models like Llama and Gemma can run on my laptop with Ollama.
- Closed models like GPT and Gemini work only through API.
- Groq cloud is fast and needs internet. Ollama local is private but slow and needs RAM.
- Large model gives better answers. Small model is faster and cheaper.

Comparison Table
| Model | Speed | Quality (1-5) | Cost | Privacy |
|---|---|---|---|---|
| Groq Large gpt-oss-120b | 0.82 sec | 5 | Free tier | Cloud |
| Groq Small gpt-oss-20b | 0.41 sec | 4 | Free tier | Cloud |
| Ollama llama3.2:3b | Slow on my laptop | 3 | Free | Local, private |

My Pick for StudyBuddy
I picked Groq Large model because answers are clear and speed is good for studying. I added LLM_PROVIDER in .env so I can switch to Ollama later with one line change.
