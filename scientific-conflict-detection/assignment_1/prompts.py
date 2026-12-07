
CONFLICT_TYPES = """
- contradictory_results
- methodological_disagreement
- replication_failure
- definition_scope_mismatch
- effect_size_disagreement
- outdated_information
"""

def zero_shot_prompt(paper_a, paper_b):
    return f"""
Identify the main scientific disagreement between
the following two research papers.

Paper A:
{paper_a}

Paper B:
{paper_b}

Choose one conflict type from:
{CONFLICT_TYPES}

Return only valid JSON with the following structure:

{{
    "conflicting_claim": "...",
    "conflict_type": "...",
    "explanation": "..."
}}

The explanation must contain 2-4 sentences.
Use only the information provided.
"""

def structured_prompt(paper_a, paper_b):
    return f"""
Act as a scientific research analyst.

Compare the following research papers.

Paper A:
{paper_a}

Paper B:
{paper_b}

Before producing your answer:

1. Identify the common research question.
2. Identify the main finding of each paper.
3. Compare their findings and experimental conditions.
4. Determine the exact point of disagreement.
5. Consider whether the conflict arises from differences
   in methodology, scope or experimental evidence.
6. Acknowledge missing information instead of inventing it.

Choose one conflict type from:
{CONFLICT_TYPES}

Return only valid JSON with the following structure:

{{
    "conflicting_claim": "...",
    "conflict_type": "...",
    "explanation": "..."
}}

The explanation must contain 2-4 sentences.
Use only the information provided.
"""

PROMPT_STRATEGIES = {
    "zero_shot": zero_shot_prompt,
    "structured": structured_prompt
}