# app/tools_summarization.py

from typing import List
from .registry import register_tool


@register_tool("split_text")
def split_text_tool(text: str, max_chunk_words: int = 80) -> List[str]:
    """Split text into chunks of up to max_chunk_words."""
    words = text.split()
    chunks: List[str] = []
    for i in range(0, len(words), max_chunk_words):
        chunk = " ".join(words[i: i + max_chunk_words])
        chunks.append(chunk)
    return chunks


@register_tool("summarize_chunk")
def summarize_chunk_tool(chunk: str, max_words: int = 30) -> str:
    """Naive 'summary': first N words of the chunk."""
    words = chunk.split()
    if len(words) <= max_words:
        return chunk
    return " ".join(words[:max_words]) + "..."


@register_tool("merge_summaries")
def merge_summaries_tool(summaries: List[str]) -> str:
    """Merge chunk summaries into one text."""
    return " ".join(summaries)


@register_tool("refine_summary")
def refine_summary_tool(summary: str, target_max_words: int = 80) -> str:
    """Refine by trimming to a word limit."""
    words = summary.split()
    if len(words) <= target_max_words:
        return summary
    return " ".join(words[:target_max_words]) + "..."


@register_tool("count_words")
def count_words_tool(text: str) -> int:
    """Count words in a string."""
    return len(text.split())