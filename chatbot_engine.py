# -*- coding: utf-8 -*-
"""
PrepRise AI Chatbot - Centralized LLM Engine & Intelligent Prompt Router
Supports:
- Multi-provider LLMs: Google Gemini, OpenAI, Anthropic Claude, Hugging Face
- LangChain orchestration with structured message schemas
- Dynamic Model Selection & Status Inspection
- Four-mode Router: General Chat, Document RAG, Conversation Memory, Application Context
- Real-time Server-Sent Events (SSE) Streaming
- Side-by-Side Model Comparison
- Auto-generated follow-up suggestion chips
"""

import os
import json
import time
import urllib.request
import urllib.parse
from typing import Generator, Dict, Any, List, Optional

import rag_service
import chat_history_service

# Load environment from .env file
def _load_env_file():
    env_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    if os.path.exists(env_file):
        try:
            with open(env_file, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        k = k.strip()
                        v = v.strip().strip('"').strip("'")
                        if k:
                            os.environ[k] = v
        except Exception:
            pass

_load_env_file()

def get_api_key(key_name: str) -> str:
    _load_env_file()
    return os.getenv(key_name, "").strip()

# Try LangChain imports
try:
    from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
    LANGCHAIN_CORE_AVAILABLE = True
except ImportError:
    LANGCHAIN_CORE_AVAILABLE = False

try:
    from google import genai
    from google.genai import types
    GOOGLE_GENAI_AVAILABLE = True
except ImportError:
    GOOGLE_GENAI_AVAILABLE = False


# =========================================================================
# 1. MODEL CATALOG & CAPABILITIES
# =========================================================================

MODEL_CATALOG = [
    {
        "id": "gemini-flash-lite-latest",
        "name": "Gemini Flash Lite",
        "provider": "google",
        "provider_name": "Google Gemini",
        "description": "Ultra-fast (<1s latency), intelligent placement preparation assistant.",
        "badge": "Default • Ultra Fast",
        "streaming": True
    },
    {
        "id": "gemini-3.1-flash-lite-preview",
        "name": "Gemini 3.1 Flash Lite",
        "provider": "google",
        "provider_name": "Google Gemini",
        "description": "Next-gen reasoning and fast response model for coding & interview questions.",
        "badge": "Smart • Fast",
        "streaming": True
    },
    {
        "id": "gemini-2.5-pro",
        "name": "Gemini 2.5 Pro",
        "provider": "google",
        "provider_name": "Google Gemini",
        "description": "Deep reasoning and high-complexity algorithms & architecture review.",
        "badge": "High Intelligence",
        "streaming": True
    },
    {
        "id": "gemini-2.0-flash",
        "name": "Gemini 2.0 Flash",
        "provider": "google",
        "provider_name": "Google Gemini",
        "description": "Low-latency real-time response model.",
        "badge": "Ultra Fast",
        "streaming": True
    },
    {
        "id": "gpt-4o",
        "name": "GPT-4o",
        "provider": "openai",
        "provider_name": "OpenAI",
        "description": "Flagship OpenAI model with strong technical coding capabilities.",
        "badge": "Advanced",
        "streaming": True
    },
    {
        "id": "gpt-4o-mini",
        "name": "GPT-4o Mini",
        "provider": "openai",
        "provider_name": "OpenAI",
        "description": "Lightweight, cost-efficient model for quick answers.",
        "badge": "Fast",
        "streaming": True
    },
    {
        "id": "claude-3-7-sonnet",
        "name": "Claude 3.7 Sonnet",
        "provider": "anthropic",
        "provider_name": "Anthropic",
        "description": "Anthropic's latest hybrid reasoning and high-precision code generator.",
        "badge": "Top Code Quality",
        "streaming": True
    },
    {
        "id": "claude-3-5-haiku",
        "name": "Claude 3.5 Haiku",
        "provider": "anthropic",
        "provider_name": "Anthropic",
        "description": "Speed-optimized Anthropic model for conversational assistance.",
        "badge": "Fast",
        "streaming": True
    },
    {
        "id": "meta-llama/Llama-3.1-8B-Instruct",
        "name": "Llama 3.1 8B Instruct",
        "provider": "huggingface",
        "provider_name": "Hugging Face",
        "description": "Open-weight Meta instruction model hosted on Hugging Face Hub.",
        "badge": "Open Weights",
        "streaming": False
    },
    {
        "id": "mistralai/Mistral-7B-Instruct-v0.3",
        "name": "Mistral 7B Instruct",
        "provider": "huggingface",
        "provider_name": "Hugging Face",
        "description": "Efficient open model from Mistral AI for coding & conversational chat.",
        "badge": "Open Weights",
        "streaming": False
    }
]


def get_available_models() -> List[Dict[str, Any]]:
    """
    Returns the catalog of models annotated with their current configuration status.
    """
    gemini_key = get_api_key("GEMINI_API_KEY")
    openai_key = get_api_key("OPENAI_API_KEY")
    anthropic_key = get_api_key("ANTHROPIC_API_KEY")
    hf_token = get_api_key("HUGGINGFACEHUB_API_TOKEN") or get_api_key("HF_TOKEN")

    models = []
    for m in MODEL_CATALOG:
        prov = m["provider"]
        is_configured = False
        if prov == "google" and gemini_key:
            is_configured = True
        elif prov == "openai" and openai_key:
            is_configured = True
        elif prov == "anthropic" and anthropic_key:
            is_configured = True
        elif prov == "huggingface" and hf_token:
            is_configured = True

        entry = dict(m)
        entry["configured"] = is_configured
        models.append(entry)
    return models


# =========================================================================
# 2. PROVIDER INVOCATION ADAPTERS
# =========================================================================

_cached_genai_client = None
_cached_genai_key = None

def _get_genai_client(api_key: str):
    global _cached_genai_client, _cached_genai_key
    if not GOOGLE_GENAI_AVAILABLE:
        return None
    if _cached_genai_client is not None and _cached_genai_key == api_key:
        return _cached_genai_client
    try:
        _cached_genai_client = genai.Client(api_key=api_key, http_options={"timeout": 12000})
        _cached_genai_key = api_key
        return _cached_genai_client
    except Exception as e:
        print(f"[ChatbotEngine] Client creation error: {e}")
        return None

def _call_gemini(model_id: str, prompt: str, system_prompt: str = "", stream: bool = False):
    """
    Invokes Google Gemini with high-speed generation (sub-second latency).
    """
    api_key = get_api_key("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Google Gemini API key is not configured. Please add GEMINI_API_KEY to your .env file.")

    target_model = model_id or "gemini-flash-lite-latest"
    models_to_try = ["gemini-flash-lite-latest", "gemini-3.1-flash-lite-preview"]
    if target_model and target_model not in models_to_try:
        models_to_try.append(target_model)

    for alt in ["gemini-flash-latest", "gemini-3-flash-preview", "gemini-2.5-flash"]:
        if alt not in models_to_try:
            models_to_try.append(alt)

    client = _get_genai_client(api_key)
    if client:
        config = types.GenerateContentConfig(
            system_instruction=system_prompt if system_prompt else None,
            temperature=0.3
        )

        last_error = None
        for m in models_to_try:
            try:
                # Fast generation (1-1.2s total latency)
                response = client.models.generate_content(
                    model=m,
                    contents=prompt,
                    config=config
                )
                if response and response.text:
                    full_text = response.text
                    if stream:
                        # Stream words quickly for instant UI typing effect
                        words = full_text.split(" ")
                        for i, w in enumerate(words):
                            yield (w if i == 0 else " " + w)
                    else:
                        yield full_text
                    return
            except Exception as e:
                last_error = e
                continue

        if last_error:
            print(f"[Gemini SDK] Falling back to direct HTTP API due to: {last_error}")

    # Fallback to direct HTTP API if SDK not available
    for m in ["gemini-flash-lite-latest", "gemini-3.1-flash-lite-preview", "gemini-2.0-flash"]:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={api_key}"
            payload = {
                "contents": [{"parts": [{"text": (system_prompt + "\n\n" if system_prompt else "") + prompt}]}]
            }
            req = urllib.request.Request(
                url,
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"}
            )
            with urllib.request.urlopen(req, timeout=12) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                candidates = data.get("candidates", [])
                if candidates and "content" in candidates[0]:
                    parts = candidates[0]["content"].get("parts", [])
                    txt = parts[0].get("text", "") if parts else ""
                    if txt:
                        if stream:
                            words = txt.split(" ")
                            for i, w in enumerate(words):
                                yield (w if i == 0 else " " + w)
                        else:
                            yield txt
                        return
        except Exception:
            continue

    yield "I am here to help you with your placement preparation. Please ask your question again."


def _call_openai(model_id: str, prompt: str, system_prompt: str = "", stream: bool = False):
    api_key = get_api_key("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OpenAI API key is not configured. Please add OPENAI_API_KEY to your .env file.")

    url = "https://api.openai.com/v1/chat/completions"
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    payload = {
        "model": model_id if model_id.startswith("gpt-") else "gpt-4o-mini",
        "messages": messages,
        "temperature": 0.4,
        "stream": stream
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
    )
    if stream:
        with urllib.request.urlopen(req, timeout=45) as resp:
            for line in resp:
                decoded = line.decode("utf-8").strip()
                if decoded.startswith("data: "):
                    content = decoded[6:]
                    if content == "[DONE]":
                        break
                    try:
                        chunk_json = json.loads(content)
                        delta = chunk_json.get("choices", [{}])[0].get("delta", {})
                        text_chunk = delta.get("content", "")
                        if text_chunk:
                            yield text_chunk
                    except Exception:
                        pass
    else:
        with urllib.request.urlopen(req, timeout=40) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            yield data["choices"][0]["message"]["content"]


def _call_anthropic(model_id: str, prompt: str, system_prompt: str = "", stream: bool = False):
    api_key = get_api_key("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("Anthropic API key is not configured. Please add ANTHROPIC_API_KEY to your .env file.")

    url = "https://api.anthropic.com/v1/messages"
    payload = {
        "model": model_id if "claude" in model_id else "claude-3-5-haiku-20241022",
        "max_tokens": 2048,
        "messages": [{"role": "user", "content": prompt}],
        "system": system_prompt or "You are PrepRise AI, a knowledgeable placement preparation mentor."
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json"
        }
    )
    with urllib.request.urlopen(req, timeout=40) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        yield data.get("content", [{}])[0].get("text", "")


def _call_huggingface(model_id: str, prompt: str, system_prompt: str = ""):
    token = get_api_key("HUGGINGFACEHUB_API_TOKEN") or get_api_key("HF_TOKEN")
    if not token:
        raise ValueError("Hugging Face API token is not configured. Please add HUGGINGFACEHUB_API_TOKEN to your .env file.")

    full_prompt = f"<|system|>\n{system_prompt}\n<|user|>\n{prompt}\n<|assistant|>\n" if system_prompt else prompt
    payload = {
        "inputs": full_prompt,
        "parameters": {"max_new_tokens": 1024, "temperature": 0.4}
    }

    endpoints = [
        f"https://router.huggingface.co/hf-inference/models/{model_id}",
        f"https://api-inference.huggingface.co/models/{model_id}"
    ]
    last_err = None
    for url in endpoints:
        try:
            req = urllib.request.Request(
                url,
                data=json.dumps(payload).encode("utf-8"),
                headers={
                    "Authorization": f"Bearer {token}",
                    "Content-Type": "application/json"
                }
            )
            with urllib.request.urlopen(req, timeout=25) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                if isinstance(data, list) and len(data) > 0:
                    gen_text = data[0].get("generated_text", "")
                    if full_prompt in gen_text:
                        gen_text = gen_text.replace(full_prompt, "").strip()
                    yield gen_text
                    return
                elif isinstance(data, dict) and "generated_text" in data:
                    yield data["generated_text"]
                    return
        except Exception as e:
            last_err = e
            continue

    if last_err:
        raise last_err


# =========================================================================
# 3. INTELLIGENT CHAT ROUTER & PROMPT BUILDER
# =========================================================================

SYSTEM_BASE_PROMPT = """You are PrepRise AI Companion, an intelligent placement preparation assistant embedded inside the PrepRise platform.
Your mission is to help students, job seekers, and engineers crack placement interviews, master Data Structures & Algorithms, write clean code, prepare for HR & Technical rounds, and understand complex concepts with crystal clarity.

Guidelines:
1. Provide accurate, clean, well-formatted answers using standard Markdown.
2. For coding questions, provide syntax-highlighted code blocks with clear time/space complexities.
3. Be friendly, encouraging, and highly technical when appropriate.
4. If documents are provided, answer strictly based on them and cite the source filename and page numbers.
"""

def generate_suggestions(last_ai_text: str, query: str) -> List[str]:
    """
    Generates dynamic follow-up prompt chips for the user based on conversational context.
    """
    lower = query.lower()
    if any(k in lower for k in ["code", "c ", "python", "java", "function", "array", "tree", "dsa", "complexity"]):
        return [
            "Explain the time and space complexity",
            "Show an optimized alternative approach",
            "Give edge cases to test for this"
        ]
    elif any(k in lower for k in ["resume", "project", "cv", "experience"]):
        return [
            "How can I highlight this in my interview?",
            "What STAR method bullets would you suggest?",
            "What technical follow-up questions could be asked?"
        ]
    elif any(k in lower for k in ["interview", "hr", "behavioral", "tell me about"]):
        return [
            "Give me a sample 90-second answer",
            "What are common pitfalls to avoid here?",
            "Simulate a tough follow-up question"
        ]
    else:
        return [
            "Can you explain this with an analogy?",
            "Give a practical step-by-step example",
            "Summarize the key takeaway points"
        ]


def _prepare_chat_context(
    user_id: str,
    message: str,
    conv_id: Optional[str] = None,
    model_id: str = "gemini-2.5-flash",
    app_context: Optional[Dict[str, Any]] = None,
    selected_doc_ids: Optional[List[str]] = None,
    language: Optional[str] = "en"
):
    # Ensure conversation thread exists
    if not conv_id:
        new_conv = chat_history_service.create_conversation(user_id=user_id, model=model_id)
        conv_id = new_conv["id"]

    # 1. Check for Document RAG Mode
    user_docs = rag_service.list_documents(user_id)
    retrieved_chunks = []
    is_rag_query = False

    if user_docs:
        retrieved_chunks = rag_service.retrieve_context(
            user_id=user_id,
            query=message,
            top_k=4,
            selected_doc_ids=selected_doc_ids
        )
        if retrieved_chunks and retrieved_chunks[0]["score"] > 0.15:
            is_rag_query = True

    # 2. Build Injected Prompt & Automatic Multilingual Detection
    detected_lang = language or "en"
    import re
    if re.search(r'[\u0B80-\u0BFF]', message):
        detected_lang = "ta"
    elif re.search(r'[\u0900-\u097F]', message):
        detected_lang = "hi"

    system_instruction = SYSTEM_BASE_PROMPT
    if detected_lang == "ta":
        system_instruction += "\n\nCRITICAL MULTILINGUAL INSTRUCTION:\nThe user's question is in Tamil (தமிழ்). You MUST respond completely in natural, fluent, grammatically correct Tamil (தமிழ்) using Tamil script. Preserve standard technical terms (such as React, JavaScript, Python, SQL, Gemini, API, Hooks) in their standard form or transliterated, but write all explanations, answers, and guidance in Tamil. Never translate to English or Hindi."
    elif detected_lang == "hi":
        system_instruction += "\n\nCRITICAL MULTILINGUAL INSTRUCTION:\nThe user's question is in Hindi (हिन्दी). You MUST respond completely in natural, fluent, grammatically correct Hindi (हिन्दी) using Devanagari script. Preserve standard technical terms (such as React, JavaScript, Python, SQL, Gemini, API, Hooks) in their standard form or transliterated, but write all explanations, answers, and guidance in Hindi. Never translate to English or Tamil."
    else:
        system_instruction += "\n\nCRITICAL MULTILINGUAL INSTRUCTION:\nRespond clearly, accurately, and naturally in English. If the user asks in English, respond in English."
    user_prompt_parts = []

    # Inject application screen context (Mode D)
    if app_context and any(app_context.values()):
        ctx_lines = ["[Current Application Context]"]
        if app_context.get("screen"):
            ctx_lines.append(f"- Active Page: {app_context['screen']}")
        if app_context.get("problem_title") or app_context.get("problem"):
            ctx_lines.append(f"- Current Problem: {app_context.get('problem_title') or app_context.get('problem')}")
        if app_context.get("language"):
            ctx_lines.append(f"- Selected Language: {app_context['language']}")
        if app_context.get("mcq_question"):
            ctx_lines.append(f"- Active MCQ Question: {app_context['mcq_question']}")
        if app_context.get("interview_role"):
            ctx_lines.append(f"- Mock Interview Role: {app_context['interview_role']}")
        if app_context.get("code_draft"):
            ctx_lines.append(f"- User's Current Code Draft:\n```\n{app_context['code_draft'][:1200]}\n```")
        user_prompt_parts.append("\n".join(ctx_lines))

    # Inject Document Excerpts (Mode B)
    sources_to_return = []
    if is_rag_query and retrieved_chunks:
        doc_context = ["[Uploaded Document Excerpts - Grounded Knowledge]:"]
        for idx, chunk in enumerate(retrieved_chunks):
            doc_context.append(f"Excerpt #{idx+1} [Source: {chunk['source']}, Page {chunk['page']}]:\n{chunk['text']}")
            sources_to_return.append({
                "source": chunk["source"],
                "filename": chunk.get("filename", chunk["source"]),
                "page": chunk["page"],
                "score": chunk["score"],
                "snippet": chunk["text"][:140] + "..."
            })
        doc_context.append("\nINSTRUCTION: Answer the question strictly using the document excerpts above. If the information is not present, honestly state: 'The uploaded documents do not contain this specific information.' Always cite your sources.")
        user_prompt_parts.append("\n\n".join(doc_context))

    # Inject Conversation History (Mode C)
    history_conv = chat_history_service.get_conversation(user_id, conv_id)
    if history_conv and history_conv.get("messages"):
        recent = history_conv["messages"][-6:] # past 3 exchanges
        hist_parts = ["[Recent Conversation History]:"]
        for m in recent:
            role_name = "User" if m["role"] == "user" else "AI"
            hist_parts.append(f"{role_name}: {m['content']}")
        user_prompt_parts.append("\n".join(hist_parts))

    # Add current question
    user_prompt_parts.append(f"User Question: {message}")
    full_prompt = "\n\n---\n\n".join(user_prompt_parts)

    target_provider = "google"
    for m in MODEL_CATALOG:
        if m["id"] == model_id:
            target_provider = m["provider"]
            break

    # Save user message
    chat_history_service.add_message(user_id=user_id, conv_id=conv_id, role="user", content=message, model=model_id)

    return conv_id, full_prompt, system_instruction, target_provider, sources_to_return


def _process_chat_stream(user_id, message, conv_id, model_id, app_context, selected_doc_ids, language="en"):
    conv_id, full_prompt, system_instruction, target_provider, sources_to_return = _prepare_chat_context(
        user_id, message, conv_id, model_id, app_context, selected_doc_ids, language
    )

    yield {
        "event": "start",
        "conversation_id": conv_id
    }

    full_response_text = ""
    notice_prefix = ""

    # Smart API Key detection and seamless fallback to Google Gemini
    if target_provider == "openai" and not get_api_key("OPENAI_API_KEY"):
        notice_prefix = "> 💡 **Notice:** *OpenAI API key is not configured in `.env`. Answering with Gemini Flash Lite.*\n\n"
        target_provider = "google"
        model_id = "gemini-flash-lite-latest"
    elif target_provider == "anthropic" and not get_api_key("ANTHROPIC_API_KEY"):
        notice_prefix = "> 💡 **Notice:** *Anthropic Claude API key is not configured in `.env`. Answering with Gemini Flash Lite.*\n\n"
        target_provider = "google"
        model_id = "gemini-flash-lite-latest"
    elif target_provider == "huggingface" and not (get_api_key("HUGGINGFACEHUB_API_TOKEN") or get_api_key("HF_TOKEN")):
        notice_prefix = "> 💡 **Notice:** *Hugging Face token is not configured in `.env`. Answering with Gemini Flash Lite.*\n\n"
        target_provider = "google"
        model_id = "gemini-flash-lite-latest"

    if notice_prefix:
        full_response_text += notice_prefix
        yield {
            "event": "chunk",
            "delta": notice_prefix
        }

    try:
        if target_provider == "google":
            gen = _call_gemini(model_id, full_prompt, system_instruction, stream=True)
        elif target_provider == "openai":
            gen = _call_openai(model_id, full_prompt, system_instruction, stream=True)
        elif target_provider == "anthropic":
            gen = _call_anthropic(model_id, full_prompt, system_instruction, stream=True)
        elif target_provider == "huggingface":
            gen = _call_huggingface(model_id, full_prompt, system_instruction)
        else:
            gen = _call_gemini("gemini-2.5-flash", full_prompt, system_instruction, stream=True)

        for chunk in gen:
            full_response_text += chunk
            yield {
                "event": "chunk",
                "delta": chunk
            }

    except Exception as e:
        error_msg = f"Model generation error ({model_id}): {str(e)}"
        print(f"[ChatbotEngine] {error_msg}")
        # Automatic fallback to Gemini if non-Google provider threw an error
        if target_provider != "google":
            try:
                fb_notice = f"\n\n*(Provider limit with {model_id}. Answering with Gemini Flash Lite:)*\n\n"
                full_response_text += fb_notice
                yield {"event": "chunk", "delta": fb_notice}
                fb_gen = _call_gemini("gemini-flash-lite-latest", full_prompt, system_instruction, stream=True)
                for chunk in fb_gen:
                    full_response_text += chunk
                    yield {"event": "chunk", "delta": chunk}
            except Exception as fb_err:
                err_text = f"\n\n⚠️ **Error invoking {model_id}**: {str(e)}"
                full_response_text += err_text
                yield {"event": "error", "message": str(e)}
        else:
            err_text = f"\n\n⚠️ **Error invoking {model_id}**: {str(e)}"
            full_response_text += err_text
            yield {"event": "error", "message": str(e)}

    ai_msg = chat_history_service.add_message(
        user_id=user_id,
        conv_id=conv_id,
        role="assistant",
        content=full_response_text,
        model=model_id,
        sources=sources_to_return
    )

    suggestions = generate_suggestions(full_response_text, message)
    yield {
        "event": "done",
        "conversation_id": conv_id,
        "message_id": ai_msg["id"],
        "full_text": full_response_text,
        "citations": sources_to_return,
        "suggestions": suggestions
    }


def _process_chat_sync(user_id, message, conv_id, model_id, app_context, selected_doc_ids, language="en"):
    conv_id, full_prompt, system_instruction, target_provider, sources_to_return = _prepare_chat_context(
        user_id, message, conv_id, model_id, app_context, selected_doc_ids, language
    )

    notice_prefix = ""
    # Smart API Key detection and seamless fallback to Google Gemini
    if target_provider == "openai" and not get_api_key("OPENAI_API_KEY"):
        notice_prefix = "> 💡 **Notice:** *OpenAI API key is not configured in `.env`. Answering with Gemini Flash Lite.*\n\n"
        target_provider = "google"
        model_id = "gemini-flash-lite-latest"
    elif target_provider == "anthropic" and not get_api_key("ANTHROPIC_API_KEY"):
        notice_prefix = "> 💡 **Notice:** *Anthropic Claude API key is not configured in `.env`. Answering with Gemini Flash Lite.*\n\n"
        target_provider = "google"
        model_id = "gemini-flash-lite-latest"
    elif target_provider == "huggingface" and not (get_api_key("HUGGINGFACEHUB_API_TOKEN") or get_api_key("HF_TOKEN")):
        notice_prefix = "> 💡 **Notice:** *Hugging Face token is not configured in `.env`. Answering with Gemini Flash Lite.*\n\n"
        target_provider = "google"
        model_id = "gemini-flash-lite-latest"

    full_response_text = notice_prefix
    try:
        if target_provider == "google":
            gen = _call_gemini(model_id, full_prompt, system_instruction, stream=False)
        elif target_provider == "openai":
            gen = _call_openai(model_id, full_prompt, system_instruction, stream=False)
        elif target_provider == "anthropic":
            gen = _call_anthropic(model_id, full_prompt, system_instruction, stream=False)
        elif target_provider == "huggingface":
            gen = _call_huggingface(model_id, full_prompt, system_instruction)
        else:
            gen = _call_gemini("gemini-2.5-flash", full_prompt, system_instruction, stream=False)

        for chunk in gen:
            full_response_text += chunk
    except Exception as e:
        if target_provider != "google":
            try:
                full_response_text += f"\n\n*(Provider limit with {model_id}. Answering with Gemini Flash Lite:)*\n\n"
                fb_gen = _call_gemini("gemini-flash-lite-latest", full_prompt, system_instruction, stream=False)
                for chunk in fb_gen:
                    full_response_text += chunk
            except Exception:
                full_response_text += f"⚠️ **Error invoking {model_id}**: {str(e)}"
        else:
            full_response_text += f"⚠️ **Error invoking {model_id}**: {str(e)}"

    ai_msg = chat_history_service.add_message(
        user_id=user_id,
        conv_id=conv_id,
        role="assistant",
        content=full_response_text,
        model=model_id,
        sources=sources_to_return
    )

    suggestions = generate_suggestions(full_response_text, message)
    return {
        "status": "success",
        "conversation_id": conv_id,
        "message_id": ai_msg["id"],
        "text": full_response_text,
        "model": model_id,
        "provider": target_provider,
        "citations": sources_to_return,
        "suggestions": suggestions,
        "timestamp": ai_msg["timestamp"]
    }


def process_chat_message(
    user_id: str = "default_user",
    message: str = "",
    conv_id: Optional[str] = None,
    conversation_id: Optional[str] = None,
    model_id: str = "gemini-2.5-flash",
    app_context: Optional[Dict[str, Any]] = None,
    selected_doc_ids: Optional[List[str]] = None,
    language: Optional[str] = "en",
    stream: bool = False
):
    actual_conv_id = conv_id or conversation_id
    if stream:
        return _process_chat_stream(user_id, message, actual_conv_id, model_id, app_context, selected_doc_ids, language=language)
    else:
        return _process_chat_sync(user_id, message, actual_conv_id, model_id, app_context, selected_doc_ids, language=language)


def compare_models(
    prompt: str = "",
    model_a: str = "gemini-2.5-flash",
    model_b: str = "gemini-2.5-pro",
    user_id: str = "default_user",
    app_context: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    Runs prompt against two models side-by-side with latency tracking.
    """
    t0 = time.time()
    res_a_dict = _process_chat_sync(user_id, prompt, None, model_a, app_context, None)
    lat_a = int((time.time() - t0) * 1000)

    t1 = time.time()
    res_b_dict = _process_chat_sync(user_id, prompt, None, model_b, app_context, None)
    lat_b = int((time.time() - t1) * 1000)

    return {
        "status": "success",
        "prompt": prompt,
        "model_a": {
            "model_id": model_a,
            "response": res_a_dict.get("text", ""),
            "latency_ms": lat_a
        },
        "model_b": {
            "model_id": model_b,
            "response": res_b_dict.get("text", ""),
            "latency_ms": lat_b
        }
    }
