from collections import Counter, defaultdict
import json
import re
from pathlib import Path
from statistics import mean

from sentence_transformers import SentenceTransformer

from rag.generator import generate_answer
from rag.retriever import MODEL_NAME


EVALUATION_PATH = (
    Path(__file__).resolve().parent / "data" / "yokai_evaluation_database.json"
)
SIMILARITY_THRESHOLD = 0.50
METRIC_NAMES = ("semantic_accuracy", "similarity", "precision", "recall", "f1")


def normalize(text: str) -> str:
    return " ".join(re.findall(r"\w+", text.casefold()))


def score_answer(
    expected: str,
    predicted: str,
    similarity: float,
) -> dict[str, float]:
    expected_tokens = Counter(normalize(expected).split())
    predicted_tokens = Counter(normalize(predicted).split())
    overlapping_tokens = sum((expected_tokens & predicted_tokens).values())
    expected_count = sum(expected_tokens.values())
    predicted_count = sum(predicted_tokens.values())

    precision = overlapping_tokens / predicted_count if predicted_count else 0.0
    recall = overlapping_tokens / expected_count if expected_count else 0.0
    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall
        else 0.0
    )

    return {
        "semantic_accuracy": float(similarity >= SIMILARITY_THRESHOLD),
        "similarity": similarity,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }


def print_summary(label: str, rows: list[dict[str, object]]) -> None:
    averages = {
        metric: mean(float(row[metric]) for row in rows)
        for metric in METRIC_NAMES
    }
    print(
        f"{label}: "
        f"semantic accuracy (similarity >= {SIMILARITY_THRESHOLD:.2f})="
        f"{averages['semantic_accuracy']:.1%}, "
        f"mean similarity={averages['similarity']:.1%}, "
        f"token precision={averages['precision']:.1%}, "
        f"token recall={averages['recall']:.1%}, "
        f"token F1={averages['f1']:.1%}"
    )


def evaluate() -> None:
    with EVALUATION_PATH.open("r", encoding="utf-8") as evaluation_file:
        test_cases = json.load(evaluation_file)

    if not isinstance(test_cases, list) or not test_cases:
        raise ValueError(f"No evaluation cases found in {EVALUATION_PATH}")

    results: list[dict[str, object]] = []
    results_by_category: dict[str, list[dict[str, object]]] = defaultdict(list)
    similarity_model = SentenceTransformer(MODEL_NAME)

    for case in test_cases:
        question = case["question"]
        expected = case["expected_answer"]
        if not isinstance(question, str) or not isinstance(expected, str):
            raise ValueError(
                f"Invalid question or expected_answer in case {case.get('id')}"
            )

        predicted = generate_answer(question)
        if not isinstance(predicted, str) or not predicted.strip():
            raise RuntimeError(
                f"Generator returned no answer for case {case.get('id')}"
            )

        embeddings = similarity_model.encode(
            [expected, predicted],
            normalize_embeddings=True,
        )
        similarity = float(embeddings[0] @ embeddings[1])
        result = {
            "id": case.get("id", "unknown"),
            "category": case.get("category", "uncategorized"),
            **score_answer(expected, predicted, similarity),
        }
        results.append(result)
        results_by_category[str(result["category"])].append(result)
        print(
            f"{result['id']}: "
            f"similarity={result['similarity']:.3f}, "
            f"correct={bool(result['semantic_accuracy'])}, "
            f"P={result['precision']:.1%}, "
            f"R={result['recall']:.1%}, "
            f"F1={result['f1']:.1%}"
        )

    print()
    print_summary("Overall", results)
    for category, category_results in sorted(results_by_category.items()):
        print_summary(category, category_results)


if __name__ == "__main__":
    evaluate()