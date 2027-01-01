
import json
import csv
import time
import requests
from pathlib import Path

# Project configuration
MODEL = "llama3.2:1b"
API_URL = "http://localhost:11434/api/generate"

BASE_DIR = Path(__file__).resolve().parent

PROMPT_FILE = BASE_DIR / "data" / "test_prompts.json"
RESULT_FILE = BASE_DIR / "results" / "measurements.csv"

# Generation configurations to compare
CONFIGURATIONS = [
    {"name": "config_A", "temperature": 0.2, "top_p": 0.8, "num_predict": 256},
    {"name": "config_B", "temperature": 0.5, "top_p": 0.9, "num_predict": 256},
    {"name": "config_C", "temperature": 0.8, "top_p": 0.95, "num_predict": 256}
]

# Load test prompts
with open(PROMPT_FILE, "r", encoding="utf-8") as file:
    prompts = json.load(file)

results = []

print("=" * 65)
print("GENERATION DEFAULTS EXPERIMENT")
print("=" * 65)

# Run each configuration
for config in CONFIGURATIONS:

    print(f"\nTesting {config['name']}")

    for item in prompts:

        payload = {
            "model": MODEL,
            "prompt": item["prompt"],
            "stream": False,
            "options": {
                "temperature": config["temperature"],
                "top_p": config["top_p"],
                "num_predict": config["num_predict"]
            }
        }

        try:
            start_time = time.perf_counter()

            response = requests.post(
                API_URL,
                json=payload,
                timeout=300
            )

            response.raise_for_status()
            data = response.json()

            end_time = time.perf_counter()

            duration = end_time - start_time

            eval_count = data.get("eval_count", 0)
            eval_duration = data.get("eval_duration", 0)

            tokens_per_second = (
                eval_count / (eval_duration / 1_000_000_000)
                if eval_duration > 0 else 0
            )

            result = {
                "config": config["name"],
                "temperature": config["temperature"],
                "top_p": config["top_p"],
                "num_predict": config["num_predict"],
                "prompt_id": item["id"],
                "category": item["category"],
                "duration_seconds": round(duration, 3),
                "generated_tokens": eval_count,
                "tokens_per_second": round(tokens_per_second, 2),
                "response": data.get("response", "")
            }

            results.append(result)

            print(
                f"Prompt {item['id']} | "
                f"Time: {duration:.2f}s | "
                f"Tokens: {eval_count}"
            )

        except requests.RequestException as error:
            print(f"Error for prompt {item['id']}: {error}")

# Save measurements
if results:
    with open(RESULT_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nExperiment completed!")
    print(f"Successful runs: {len(results)}")
    print(f"Results saved to: {RESULT_FILE}")

else:
    print("\nNo successful measurements were collected.")
