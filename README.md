# Google ADK Voice Agents Workshop

A hands-on workshop focused on building AI voice agents using **Google Agent Development Kit (ADK)** and the **Gemini Live API**.

This workshop provided practical experience in moving from a basic AI agent to a real-time voice agent with tool calling, audio streaming, transcription, interruption handling, error handling, and production-oriented considerations.

## 🚀 What I Learned

During the workshop, I explored:

* Building a basic AI agent using **Google ADK**
* Creating and integrating **function tools** with an AI agent
* Building a **room-finding tool** that can be called by the agent
* Working with **Gemini Live API** for real-time voice interactions
* Handling microphone input and native audio
* Understanding **real-time audio streaming**
* Working with **WebSockets** for bidirectional communication
* Implementing speech transcription and agent events
* Handling slow and failing tools gracefully
* Understanding timeout and structured error handling
* Exploring session resilience and production-hardening techniques

## 🛠️ Technologies Used

* **Python**
* **Google ADK**
* **Gemini API**
* **Gemini Live API**
* **uv**
* **FastAPI**
* **WebSockets**
* **Real-time Audio**
* **AI Agent Tool Calling**

## 📚 Workshop Progression

The workshop followed a progressive approach:

| Stage | Topic                | Key Learning                                              |
| ----- | -------------------- | --------------------------------------------------------- |
| 01    | Basic Agent          | Creating and configuring an ADK agent                     |
| 02    | Tool Calling         | Connecting functions/tools to an AI agent                 |
| 03    | Voice Agent          | Enabling real-time voice interaction                      |
| 04    | Failure Handling     | Working with delays, timeouts and tool failures           |
| 05    | Custom Streaming     | Understanding WebSockets, audio, events and transcription |
| 06    | Production Hardening | Session resilience, controls, budgets and safe logging    |

The workshop was structured around runnable checkpoints, allowing each concept to be explored independently.

## 🎙️ Voice Agent

One of the main parts of the workshop was creating a voice-enabled agent using the Gemini Live API.

The voice agent could:

* Receive spoken input through a microphone
* Understand the user's request
* Decide when to call a tool
* Return responses through audio
* Work with real-time streaming

The workshop specifically demonstrated switching from a text model to a Live API model for microphone input and native audio.

## 🔧 Tool Calling

I also explored how AI agents can interact with external functions instead of only generating text.

The workshop used a `find_rooms` function as an example, allowing the agent to determine when it needed to call a tool based on the user's request.

This helped me understand the basic architecture behind **tool-using AI agents**.

## 🌐 Custom Streaming Application

The advanced section introduced a custom streaming application using:

* FastAPI
* WebSockets
* `run_live`
* `LiveRequestQueue`
* Audio streaming
* Agent events
* Transcription

The custom application demonstrated how the ADK development UI can be extended into a more customized real-time application.

## 🧪 Failure Handling

An important part of the workshop was intentionally introducing delays and failures into tools.

This demonstrated how an agent should handle:

* Slow responses
* Timeouts
* Tool failures
* Structured errors
* Avoiding unnecessary retries

The goal was to make the agent fail gracefully instead of exposing internal Python exceptions to the user.

## 🔐 Key Takeaways

This workshop helped me understand that building an AI application goes beyond simply connecting an LLM to a prompt.

Some of my key takeaways were:

1. **AI agents can interact with external tools and services.**
2. **Real-time voice agents require streaming communication and session management.**
3. **WebSockets are useful for bidirectional real-time communication.**
4. **Error and failure handling are essential for reliable AI applications.**
5. **Production AI systems need additional controls around sessions, budgets, logging and resilience.**

## 📖 Resources

* [Google ADK Streaming Quickstart](https://adk.dev/get-started/streaming/)
* [ADK Python Streaming Guide](https://adk.dev/live/get-started/streaming-python/)
* [Gemini Live API](https://ai.google.dev/gemini-api/docs/live-api/get-started-sdk)
* [Gemini Models Documentation](https://ai.google.dev/gemini-api/docs/latest-model)

## 🙌 Workshop Outcome

This workshop gave me hands-on exposure to **AI agent development, function calling, real-time voice interaction, streaming architectures, and production considerations** using Google's AI ecosystem.

It was a valuable experience in understanding how modern AI agents can move from simple text-based interactions toward **real-time, tool-enabled applications**.
