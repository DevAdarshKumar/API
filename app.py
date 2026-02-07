


def GROQM() -> list:
    R = [
        {
            "id": "openai/gpt-oss-120b",
            "owned_by": "OpenAI",
            "context_window": 131072,
            "max_completion_tokens": 65536
        },
        {
            "id": "moonshotai/kimi-k2-instruct",
            "owned_by": "Moonshot AI",
            "context_window": 131072,
            "max_completion_tokens": 16384
        },
        {
            "id": "canopylabs/orpheus-v1-english",
            "owned_by": "Canopy Labs",
            "context_window": 4000,
            "max_completion_tokens": 50000
        },
        {
            "id": "llama-3.1-8b-instant",
            "owned_by": "Meta",
            "context_window": 131072,
            "max_completion_tokens": 131072
        },
        {
            "id": "whisper-large-v3",
            "owned_by": "OpenAI",
            "context_window": 448,
            "max_completion_tokens": 448
        },
        {
            "id": "meta-llama/llama-4-scout-17b-16e-instruct",
            "owned_by": "Meta",
            "context_window": 131072,
            "max_completion_tokens": 8192
        },
        {
            "id": "allam-2-7b",
            "owned_by": "SDAIA",
            "context_window": 4096,
            "max_completion_tokens": 4096
        },
        {
            "id": "groq/compound",
            "owned_by": "Groq",
            "context_window": 131072,
            "max_completion_tokens": 8192
        },
        {
            "id": "canopylabs/orpheus-arabic-saudi",
            "owned_by": "Canopy Labs",
            "context_window": 4000,
            "max_completion_tokens": 50000
        },
        {
            "id": "llama-3.3-70b-versatile",
            "owned_by": "Meta",
            "context_window": 131072,
            "max_completion_tokens": 32768
        },
        {
            "id": "qwen/qwen3-32b",
            "owned_by": "Alibaba Cloud",
            "context_window": 131072,
            "max_completion_tokens": 40960
        },
        {
            "id": "meta-llama/llama-prompt-guard-2-22m",
            "owned_by": "Meta",
            "context_window": 512,
            "max_completion_tokens": 512
        },
        {
            "id": "groq/compound-mini",
            "owned_by": "Groq",
            "context_window": 131072,
            "max_completion_tokens": 8192
        },
        {
            "id": "meta-llama/llama-guard-4-12b",
            "owned_by": "Meta",
            "context_window": 131072,
            "max_completion_tokens": 1024
        },
        {
            "id": "openai/gpt-oss-20b",
            "owned_by": "OpenAI",
            "context_window": 131072,
            "max_completion_tokens": 65536
        },
        {
            "id": "openai/gpt-oss-safeguard-20b",
            "owned_by": "OpenAI",
            "context_window": 131072,
            "max_completion_tokens": 65536
        },
        {
            "id": "meta-llama/llama-4-maverick-17b-128e-instruct",
            "owned_by": "Meta",
            "context_window": 131072,
            "max_completion_tokens": 8192
        },
        {
            "id": "moonshotai/kimi-k2-instruct-0905",
            "owned_by": "Moonshot AI",
            "context_window": 262144,
            "max_completion_tokens": 16384
        }
    ]
    return R




def LLMCM() -> list:
    R = [
        {
            "id": "@cf/aisingapore/gemma-sea-lion-v4-27b-it",
            "owned_by": "AI Singapore",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/deepseek-ai/deepseek-r1-distill-qwen-32b",
            "owned_by": "DeepSeek AI",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/defog/sqlcoder-7b-2",
            "owned_by": "Defog",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/google/gemma-2b-it-lora",
            "owned_by": "Google",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/google/gemma-3-12b-it",
            "owned_by": "Google",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/ibm-granite/granite-4.0-h-micro",
            "owned_by": "IBM",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/meta/llama-2-7b-chat-fp16",
            "owned_by": "Meta",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/meta/llama-2-7b-chat-int8",
            "owned_by": "Meta",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/meta/llama-3-8b-instruct",
            "owned_by": "Meta",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/meta/llama-3-8b-instruct-awq",
            "owned_by": "Meta",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/meta/llama-3.1-70b-instruct",
            "owned_by": "Meta",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/meta/llama-3.1-8b-instruct",
            "owned_by": "Meta",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/meta/llama-3.2-1b-instruct",
            "owned_by": "Meta",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/meta/llama-3.2-3b-instruct",
            "owned_by": "Meta",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/meta/llama-3.3-70b-instruct-fp8-fast",
            "owned_by": "Meta",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/meta/llama-4-scout-17b-16e-instruct",
            "owned_by": "Meta",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/microsoft/phi-2",
            "owned_by": "Microsoft",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/mistral/mistral-7b-instruct-v0.2-lora",
            "owned_by": "Mistral AI",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/mistralai/mistral-small-3.1-24b-instruct",
            "owned_by": "Mistral AI",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/qwen/qwen2.5-coder-32b-instruct",
            "owned_by": "Alibaba Cloud",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/qwen/qwen3-30b-a3b-fp8",
            "owned_by": "Alibaba Cloud",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@cf/qwen/qwq-32b",
            "owned_by": "Alibaba Cloud",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@hf/google/gemma-7b-it",
            "owned_by": "Google",
            "context_window": None,
            "max_completion_tokens": None
        },
        {
            "id": "@hf/meta-llama/meta-llama-3-8b-instruct",
            "owned_by": "Meta",
            "context_window": None,
            "max_completion_tokens": None
        }
    ]
    return R





