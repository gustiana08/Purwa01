"""Wrapper buat Anthropic Claude API."""
from __future__ import annotations

from typing import List, Dict
from anthropic import AsyncAnthropic

import config


class ClaudeChat:
    """Klien async buat ngobrol sama Claude."""

    def __init__(self) -> None:
        self.client = AsyncAnthropic(api_key=config.ANTHROPIC_API_KEY)
        self.model = config.CLAUDE_MODEL
        self.system_prompt = config.SYSTEM_PROMPT
        self.max_tokens = config.MAX_TOKENS

    async def reply(self, history: List[Dict[str, str]]) -> str:
        """
        Kirim history ke Claude dan balikin text response.

        history format:
            [{"role": "user"|"assistant", "content": "..."}, ...]
        """
        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            system=self.system_prompt,
            messages=history,
        )
        # response.content adalah list content blocks
        parts = [block.text for block in response.content if block.type == "text"]
        return "\n".join(parts).strip() or "(empty response)"
