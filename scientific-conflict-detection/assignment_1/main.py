
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai

from prompts import PROMPT_STRATEGIES


BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "inputs"
OUTPUT_DIR = BASE_DIR / "outputs"

load_dotenv(BASE_DIR.parent / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")

if not API_KEY or not MODEL:
    raise ValueError("Configure GEMINI_API_KEY and GEMINI_MODEL in .env")

client = genai.Client(api_key=API_KEY)

OUTPUT_DIR.mkdir(exist_ok=True)


def read_paper(filename):
    path = INPUT_DIR / filename
    return path.read_text(encoding="utf-8")


def call_llm(prompt):
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "temperature": 0.2,
            "response_mime_type": "application/json"
        }
    )

    result = json.loads(response.text)

    required_fields = {
        "conflicting_claim",
        "conflict_type",
        "explanation"
    }

    if not isinstance(result, dict):
        raise ValueError("Expected a JSON object")

    if not required_fields.issubset(result):
        raise ValueError("Missing required JSON fields")

    return result


def run_experiments():

    for pair in range(1, 4):

        paper_a = read_paper(f"pair_{pair}_a.txt")
        paper_b = read_paper(f"pair_{pair}_b.txt")

        for strategy_name, strategy in PROMPT_STRATEGIES.items():

            output_file = OUTPUT_DIR / (
                f"pair_{pair}_{strategy_name}.json"
            )

            # Skip previously completed experiments
            if output_file.exists():
                print(f"Skipping: {output_file.name}")
                continue

            print(f"Running Pair {pair}: {strategy_name}")

            prompt = strategy(paper_a, paper_b)

            try:
                result = call_llm(prompt)

                output_data = {
                    "pair_id": f"shraddha-pair{pair}",
                    "strategy": strategy_name,
                    "model": MODEL,
                    **result
                }

                with open(output_file, "w", encoding="utf-8") as f:
                    json.dump(
                        output_data,
                        f,
                        indent=4,
                        ensure_ascii=False
                    )

                print(f"Saved: {output_file.name}")

            except Exception as error:
                print(f"Experiment failed: {error}")

    print("Experiment run finished.")


if __name__ == "__main__":
    run_experiments()
