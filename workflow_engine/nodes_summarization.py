# app/nodes_summarization.py

from typing import List
from .registry import State, register_node, tool_registry


@register_node("split_text")
def node_split_text(state: State):
    """
    Node 1: Split input text into chunks.
    Expects: state["input_text"], optional state["chunk_size"]
    Produces: state["chunks"]
    """
    text: str = state.get("input_text", "")
    if not text:
        raise ValueError("Missing 'input_text' in state for node 'split_text'.")

    chunk_size: int = state.get("chunk_size", 80)
    chunks = tool_registry["split_text"](text, chunk_size)
    state["chunks"] = chunks
    return "generate_summaries"


@register_node("generate_summaries")
def node_generate_summaries(state: State):
    """
    Node 2: Generate summaries for each chunk.
    Expects: state["chunks"], optional state["chunk_summary_size"]
    Produces: state["chunk_summaries"]
    """
    chunks: List[str] = state.get("chunks", [])
    if not chunks:
        raise ValueError("Missing 'chunks' in state for node 'generate_summaries'.")

    max_words: int = state.get("chunk_summary_size", 30)
    chunk_summaries: List[str] = []
    for chunk in chunks:
        s = tool_registry["summarize_chunk"](chunk, max_words)
        chunk_summaries.append(s)

    state["chunk_summaries"] = chunk_summaries
    return "merge_summaries"


@register_node("merge_summaries")
def node_merge_summaries(state: State):
    """
    Node 3: Merge chunk summaries into a single draft summary.
    Expects: state["chunk_summaries"]
    Produces: state["draft_summary"]
    """
    chunk_summaries: List[str] = state.get("chunk_summaries", [])
    if not chunk_summaries:
        raise ValueError("Missing 'chunk_summaries' in state for node 'merge_summaries'.")

    draft = tool_registry["merge_summaries"](chunk_summaries)
    state["draft_summary"] = draft
    return "refine_summary"


@register_node("refine_summary")
def node_refine_summary(state: State):
    """
    Node 4: Refine the summary.
    Expects: state["draft_summary"] or state["final_summary"],
             optional state["target_summary_length"]
    Produces: state["final_summary"]
    """
    current: str = state.get("final_summary") or state.get("draft_summary", "")
    if not current:
        raise ValueError("Missing draft/final summary in state for node 'refine_summary'.")

    target_words: int = state.get("target_summary_length", 80)
    refined = tool_registry["refine_summary"](current, target_words)
    state["final_summary"] = refined
    return "check_length"


@register_node("check_length")
def node_check_length(state: State):
    """
    Node 5: Check if final_summary is under the word limit.
    - If yes: stop.
    - If no: loop back to refine_summary.
    Also: guard with max_iterations.
    """
    final_summary: str = state.get("final_summary", "")
    if not final_summary:
        raise ValueError("Missing 'final_summary' in state for node 'check_length'.")

    max_len: int = state.get("target_summary_length", 80)
    current_words = tool_registry["count_words"](final_summary)

    iterations: int = state.get("iterations", 0)
    state["iterations"] = iterations + 1
    max_iterations: int = state.get("max_iterations", 10)

    if current_words <= max_len:
        state["done"] = True
        state["reason"] = "summary_within_limit"
        return None
    elif state["iterations"] >= max_iterations:
        state["done"] = False
        state["reason"] = "max_iterations_reached"
        return None
    else:
        return "refine_summary"