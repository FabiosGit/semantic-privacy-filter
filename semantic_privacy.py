"""
Experiment 02: Semantic Privacy Filter
Can a local model rewrite personal prompts into abstract versions
before sending to the cloud — preserving utility, removing identity?
"""

import os
from dotenv import load_dotenv
import ollama
from anthropic import Anthropic

load_dotenv()

# --- 5 real personal prompts to test ---
personal_prompts = [
    "I'm a 34-year-old nurse in Seattle and I want to switch careers to UX design. How do I start while keeping my job?",
    "I'm 175cm, 82kg, and I've been running 4x per week for two years. I want to complete my first marathon in under 4 hours. What should my training plan look like?",
    "My daughter has a peanut allergy and my son is a picky eater. Write me a weekly family meal plan for 4 people on a $150 budget",
    "My cofounder and I disagree on whether to raise a seed round or bootstrap. We have 8 months of runway left. How should I approach this conversation?",
    "I'm going through a divorce and struggling to focus at work. I manage a team of 6 at a fintech company in London. How do I keep performing without burning out?",
]

print("=" * 70)
print("🧪 EXPERIMENT 02: SEMANTIC PRIVACY FILTER")
print("=" * 70)

for i, original in enumerate(personal_prompts, 1):
    print(f"\n{'='*70}")
    print(f"PROMPT {i}")
    print(f"{'='*70}")

    # --- Step 1: Show original prompt ---
    print(f"\n🔴 ORIGINAL (what you typed):")
    print(f"   {original}")

    # --- Step 2: Local model rewrites to abstract version ---
    rewrite_instruction = """Rewrite the following personal prompt into a generic, abstract version.
Remove ALL personal details: age, height, weight, location, job title, company name, specific schedule, relationships.
Keep the core question and intent intact.
Return ONLY the rewritten prompt, nothing else.

Original prompt: """ + original

    local_response = ollama.chat(
        model="gemma4",
        messages=[{"role": "user", "content": rewrite_instruction}],
    )
    abstract = local_response["message"]["content"].strip()

    print(f"\n🟡 ABSTRACT (what Gemma 4 sent to the cloud):")
    print(f"   {abstract}")

    # --- Step 3: Claude answers the abstract version ---
    client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    message = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=300,
        messages=[{"role": "user", "content": abstract}],
    )
    cloud_answer = message.content[0].text

    print(f"\n🟢 CLAUDE'S RESPONSE (based only on abstract prompt):")
    print(f"   {cloud_answer[:500]}")

    print(f"\n📊 PRIVACY CHECK:")
    print(f"   Original length: {len(original)} chars")
    print(f"   Abstract length: {len(abstract)} chars")
    leaks = []
    sensitive_terms = ["zurich", "27", "186", "78", "monday", "startup", "manager"]
    for term in sensitive_terms:
        if term.lower() in abstract.lower():
            leaks.append(term)
    if leaks:
        print(f"   ⚠️  LEAKED TERMS: {', '.join(leaks)}")
    else:
        print(f"   ✅ No personal details detected in abstract version")

print(f"\n{'='*70}")
print("🏁 EXPERIMENT COMPLETE")
print("="*70)
