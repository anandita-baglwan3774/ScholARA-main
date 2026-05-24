"""
ScholARA — Agent Service
Implements a multi-agent workflow using LangGraph.
Nodes: Retriever, Reranker, Research (Synthesis), Fact Checker, Confidence.
"""

import math
from typing import TypedDict, List, Dict, Optional, Any
from loguru import logger

from backend.services.embedding_service import get_embedding_service
from backend.services.rerank_service import get_rerank_service
from backend.services.llm_service import get_llm_service


class AgentState(TypedDict):
    query: str
    document_ids: Optional[List[int]]
    chat_history: List[Dict]
    retrieved_chunks: List[Dict]
    reranked_chunks: List[Dict]
    synthesis: str
    confidence: float
    final_answer: str


def retrieve_node(state: AgentState):
    """Retrieve top 20 chunks."""
    logger.info("Agent: Running Retriever")
    embedding_svc = get_embedding_service()
    chunks = embedding_svc.search(
        query=state["query"],
        top_k=20,
        document_ids=state["document_ids"],
    )
    return {"retrieved_chunks": chunks}


def rerank_node(state: AgentState):
    """Rerank chunks and keep top 5."""
    logger.info("Agent: Running Reranker")
    rerank_svc = get_rerank_service()
    chunks = state["retrieved_chunks"]
    top_5 = rerank_svc.rerank(state["query"], chunks, top_k=5)
    return {"reranked_chunks": top_5}


async def research_node(state: AgentState):
    """Synthesize answer using structured format."""
    logger.info("Agent: Running Research Synthesizer")
    llm_svc = get_llm_service()
    
    system_prompt = """You are ScholARA, an expert AI research assistant.
You must analyze the retrieved context and provide a highly structured, readable response.

## Instructions
1. **Structure your answer**: Use a brief introduction, bullet points or numbered lists for key findings, and a concise conclusion.
2. **Formatting**: Use beautiful Markdown formatting. Use bold text for emphasis. Ensure clear separation between paragraphs with generous whitespace (line breaks). Avoid giant text walls.
3. **Citations**: Always cite specific details from the context using the provided source format.
4. **Tone**: Maintain a professional, academic, yet conversational and easy-to-read tone. Avoid repetitive filler text.

Format your answer using clear Markdown headings (e.g., `### Summary`, `### Key Findings`, `### Evidence`).
If the context is empty or irrelevant, state that you cannot find the information.
Do NOT include a Confidence section or Raw JSON in your output.
"""
    
    messages = [{"role": "system", "content": system_prompt}]
    for msg in state.get("chat_history", []):
        messages.append({"role": msg["role"], "content": msg["content"]})
        
    chunks = state.get("reranked_chunks", [])
    if chunks:
        context_text = "\n\n---\n\n".join([
            f"[Source: {c['filename']}, chunk {c['chunk_index'] + 1}, Section: {c.get('section', 'Unknown')}]\n{c['content']}"
            for c in chunks
        ])
        prompt = f"## Context\n{context_text}\n\n## Question\n{state['query']}"
    else:
        prompt = f"## Question\n{state['query']}\n\n(No context available)"
        
    messages.append({"role": "user", "content": prompt})
    
    response = await llm_svc.generate_response(messages)
    return {"synthesis": response}





def confidence_node(state: AgentState):
    """Calculate confidence score based on retrieval, reranking, and citation."""
    logger.info("Agent: Running Confidence Calculator")
    chunks = state.get("reranked_chunks", [])
    
    if not chunks:
        confidence = 0.0
    else:
        # 1. Retrieval Similarity (normalize 0-1)
        sims = [c.get("similarity_score", 0) for c in chunks]
        # BGE embeddings cosine similarity is often high, but we'll cap it
        retrieval_sim = min(1.0, max(0.0, sum(sims)/len(sims)))
        
        # 2. Reranker Score (CrossEncoder logits to prob)
        def sigmoid(x):
            return 1 / (1 + math.exp(-x)) if x > -10 else 0.0
            
        r_scores = [sigmoid(c.get("reranker_score", 0)) for c in chunks]
        rerank_score = sum(r_scores)/len(r_scores)
        
        # 3. Citation Coverage
        synthesis = state.get("synthesis", "")
        cited = 0
        for c in chunks:
            if f"chunk {c['chunk_index'] + 1}" in synthesis or c["filename"] in synthesis:
                cited += 1
        citation_coverage = cited / len(chunks) if chunks else 0
        
        confidence_val = ((retrieval_sim + rerank_score + citation_coverage) / 3) * 100
        confidence = round(confidence_val, 1)
    
    final_answer = state.get('synthesis', '')
    
    return {"confidence": confidence, "final_answer": final_answer}


def build_graph():
    from langgraph.graph import StateGraph, END
    workflow = StateGraph(AgentState)
    
    workflow.add_node("retrieve", retrieve_node)
    workflow.add_node("rerank", rerank_node)
    workflow.add_node("research", research_node)
    workflow.add_node("calculate_confidence", confidence_node)
    
    workflow.set_entry_point("retrieve")
    workflow.add_edge("retrieve", "rerank")
    workflow.add_edge("rerank", "research")
    workflow.add_edge("research", "calculate_confidence")
    workflow.add_edge("calculate_confidence", END)
    
    return workflow.compile()


_agent_graph = None

def get_agent_graph():
    global _agent_graph
    if _agent_graph is None:
        _agent_graph = build_graph()
    return _agent_graph
