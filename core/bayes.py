"""Bayesian inference engine for MalwareGuard.

The model combines selected positive symptoms using a Naive Bayes
conditional-independence approximation. Unselected symptoms are not treated
as negative evidence.
"""
from __future__ import annotations

import math
from typing import Any


class KnowledgeBaseError(ValueError):
    """Raised when the knowledge base is incomplete or invalid."""


def _validate_probability(value: Any, label: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise KnowledgeBaseError(f"{label} must be a number.")
    value = float(value)
    if not 0.0 < value <= 1.0:
        raise KnowledgeBaseError(f"{label} must be in the interval (0, 1].")
    return value


def diagnose(selected_symptom_ids: list[str], knowledge_base: dict) -> list[dict]:
    """Return malware hypotheses sorted by posterior probability (descending).

    Args:
        selected_symptom_ids: IDs of symptoms explicitly selected by user.
        knowledge_base: Parsed JSON knowledge-base dictionary.

    Returns:
        List of dictionaries containing id, name, probability, and percentage.

    Raises:
        ValueError: If no symptoms are selected or an unknown ID is supplied.
        KnowledgeBaseError: If priors/likelihoods are invalid or incomplete.
    """
    if not selected_symptom_ids:
        raise ValueError("Pilih minimal satu gejala untuk melakukan diagnosis.")

    if len(selected_symptom_ids) != len(set(selected_symptom_ids)):
        raise ValueError("Daftar gejala tidak boleh berisi duplikat.")

    malware_types = knowledge_base.get("malware_types", [])
    priors = knowledge_base.get("priors", {})
    symptoms = knowledge_base.get("symptoms", [])

    if not malware_types:
        raise KnowledgeBaseError("Knowledge base tidak memiliki jenis malware.")

    malware_ids = [item["id"] for item in malware_types]
    if set(priors) != set(malware_ids):
        raise KnowledgeBaseError("Prior harus tersedia tepat untuk setiap jenis malware.")

    symptom_by_id = {item["id"]: item for item in symptoms}
    unknown = set(selected_symptom_ids) - set(symptom_by_id)
    if unknown:
        raise ValueError(f"ID gejala tidak dikenal: {', '.join(sorted(unknown))}")

    prior_values = {
        malware_id: _validate_probability(priors[malware_id], f"prior {malware_id}")
        for malware_id in malware_ids
    }
    prior_total = sum(prior_values.values())
    if not math.isclose(prior_total, 1.0, rel_tol=1e-9, abs_tol=1e-9):
        raise KnowledgeBaseError("Jumlah seluruh prior harus sama dengan 1.")

    log_scores: dict[str, float] = {}
    for malware_id in malware_ids:
        score = math.log(prior_values[malware_id])
        for symptom_id in selected_symptom_ids:
            likelihoods = symptom_by_id[symptom_id].get("likelihoods", {})
            if malware_id not in likelihoods:
                raise KnowledgeBaseError(
                    f"Likelihood {symptom_id} untuk {malware_id} tidak tersedia."
                )
            likelihood = _validate_probability(
                likelihoods[malware_id], f"likelihood {symptom_id}/{malware_id}"
            )
            score += math.log(likelihood)
        log_scores[malware_id] = score

    # Stable softmax of log-scores (equivalent to posterior normalization).
    max_log_score = max(log_scores.values())
    weights = {
        malware_id: math.exp(score - max_log_score)
        for malware_id, score in log_scores.items()
    }
    denominator = sum(weights.values())

    names = {item["id"]: item["name"] for item in malware_types}
    results = [
        {
            "id": malware_id,
            "name": names[malware_id],
            "probability": weights[malware_id] / denominator,
            "percentage": (weights[malware_id] / denominator) * 100,
        }
        for malware_id in malware_ids
    ]
    return sorted(results, key=lambda item: item["probability"], reverse=True)
