"""Test script for OpenAI-compatible provider integration.

This script is used to verify that the provider can successfully make a request
to the configured endpoint, and to capture the response text, latency, and token
usage. It is not part of the production code; it is only for validation.
"""

import asyncio
import sys
from modelbench.factories.provider_factory import ProviderFactory


async def main():
    try:
        provider = await ProviderFactory.get_provider("openai-compatible")
    except Exception as exc:
        print(f"Failed to create provider: {exc}", file=sys.stderr)
        sys.exit(1)

    # Simple test message
    messages = [{"role": "user", "content": "Hello"}]
    try:
        response = await provider.generate(messages)
    except Exception as exc:
        print(f"Error during generate: {exc}", file=sys.stderr)
        sys.exit(1)

    print("Response text:", response.text)
    print("Latency ms:", response.latency_ms)
    print("Tokens used:", response.tokens_used)


if __name__ == "__main__":
    asyncio.run(main())