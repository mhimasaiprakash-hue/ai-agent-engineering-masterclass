# Episode 01 — Notes

## How it works
Separate developer instructions from the user's question. Build the request, call the model with a timeout, and read only assistant output-text content. Report missing keys, empty input, incomplete responses, and HTTP failures clearly.

## Why mock first?
The fixture runs without a key, network, or API spend. It proves this program correctly builds and parses inputs and handles known failures. It does not measure answer quality or prove your account can access a model.

## Python standard library vs SDK
HTTP with the standard library makes the request and response visible. An SDK is usually more ergonomic when you need typed responses, retries, and streaming. Don't assume every response includes a text item. Keep configuration separate and consult official docs before changing providers.

## What an LLM answer does not establish
The program is not an agent yet. It has no action loop, tools, fresh retrieval, or source verification. Even accurate-looking text should not be presented as a verified research result.

## Troubleshooting
Start with the offline demo. In a live run, check your model configuration and permissions, distinguish rate limiting from invalid credentials, and never print the key. Add carefully bounded retries and more detailed instrumentation as the project grows.

Reference: [Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create).

## What you will be able to do

- Explain why a single model request is not an agent loop.
- Keep application instructions separate from a user's input.
- Inspect a structured response and reject incomplete or empty results.

You need Python 3.10 or newer and a terminal. The offline path requires neither packages nor an API key.

## Architecture

```mermaid
flowchart LR
    A[Question from terminal] --> B[Validate and build payload]
    B --> C{Mock flag?}
    C -->|Yes| D[Fixed fixture]
    C -->|No| E[Responses API]
    D --> F[Validate and extract assistant text]
    E --> F
    F --> G[Answer or clear error]
```

A **token** is a unit of model input or output. The **context window** limits the amount the model can handle in a request. The **fixture** is predetermined test data; it is not evidence that the live model gave the displayed answer.

## Follow the code

1. `build_payload` trims the question, rejects blank input and constructs the model, instructions and input fields. Instructions influence behavior but are not a guarantee of factual accuracy.
2. `main` selects the fixture or an optional live HTTP request. The live path sends the API key in an authorization header, never inside the prompt.
3. `call_api` encodes JSON, sets a timeout, and parses the returned JSON.
4. `extract_text` checks for a completed response and collects assistant output text. A completed payload without text still fails clearly.
5. The CLI prints the answer and exits with status 0, or reports the error and exits with status 1.

```sh
python3 --version
python3 main.py "What is a token?" --mock
python3 main.py " " --mock
python3 -m unittest -v
```

The first run returns the known token explanation. The blank input returns `Error: Enter a non-empty question.` The five tests are offline. See [sample output](examples/offline-output.txt) and [sample failure](examples/blank-input.txt).

## Alternatives and trade-offs

| Approach | Choose it when | Trade-off |
| --- | --- | --- |
| Standard-library HTTP | Learning the request protocol, or avoiding third-party dependencies | More response handling and network behavior to maintain |
| An official SDK | Building a larger integration that benefits from typed responses and built-in helpers | A dependency and its version affect your code |
| Offline fixture | Testing parsing and failure paths cheaply and repeatably | Does not test the provider, model availability, latency or answer quality |

Non-streaming output is easier to validate as a whole. Streaming can show text sooner, but you must handle partial events and failures. Choose a model available in your project after weighing task accuracy, latency, context needs and cost. Input and output token counts generally matter for usage, so measure them on representative live requests instead of assuming the mock tells you anything about cost. Sampling controls such as temperature depend on the selected model. For larger conversations, use structured messages and preserve the order and roles; do not build a prompt by concatenating untrusted text into the application instructions.

## Questions to check your understanding

1. Why can a completed response have no assistant answer text?
2. What does a mocked test verify that a live smoke test does not, and vice versa?
3. How would you change the answer style without changing the user's question?
4. What turns a one-shot LLM application into a bounded agent loop?

Try the [exercises](exercises.md) and compare the [worked solutions](solutions.py). Next: define a simple action interface and a hard limit for the agent loop.
