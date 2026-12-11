# Episode 01 — Build Your First LLM Application in Python

Start the Deep Research AI Agent project with a minimal question-in, answer-out CLI. This episode does not implement the agent loop, browse sources, or verify facts.

Requires Python 3.10+ and no third-party Python packages.

```sh
python3 main.py "What is a token?" --mock
python3 -m unittest -v
```

The mock prints a fixed fixture whatever question you pass. It tests local code, not model quality. To try the real endpoint, set OPENAI_API_KEY and OPENAI_MODEL in your private environment, choose a Responses API model available to your project, and omit `--mock`. This optional step can incur API charges. Do not paste a real key into a file, video, or repository.

[Responses API reference](https://developers.openai.com/api/reference/resources/responses/methods/create)

See [notes](notes.md) and [exercises](exercises.md).
