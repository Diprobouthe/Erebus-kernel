"""Experimental evidence diagnostics, not a truth score.

Adapted from PFC review_evaluation/review_calibration at 431c8fc946c0ac620a9af2a25e37e023d2863b7c
and ANTIVARO negative-test likelihood methodology. No external dependencies.
"""
from math import isfinite, sqrt, fsum

def probability(x):
    if isinstance(x, bool) or not isfinite(x) or not 0 <= x <= 1:
        raise ValueError("Expected probability in [0,1]")
    return x

def coverage(items):
    """Unique predefined criterion IDs mapped to (positive weight, status).
    Status: supported, contradicted, unknown, disputed.
    Bounds concern weighted criterion satisfaction, NOT hypothesis probability.
    """
    totals = dict.fromkeys(("supported", "contradicted", "unknown", "disputed"), 0.0)
    for weight, status in items.values():
        if not isfinite(weight) or weight <= 0 or status not in totals:
            raise ValueError("Invalid criterion")
        totals[status] += weight
    total = fsum(totals.values())
    if not total or not isfinite(total):
        raise ValueError("Invalid total weight")
    lo = totals["supported"] / total
    hi = 1 - totals["contradicted"] / total
    return {"coverage": (totals["supported"] + totals["contradicted"]) / total,
            "lower": lo, "upper": hi,
            "disputed": totals["disputed"] / total}

def information_prior(coverages, strength=5):
    """Historical completeness only; neutral weight for no history."""
    if not isfinite(strength) or strength <= 0:
        raise ValueError("Invalid strength")
    values = [probability(x) for x in coverages]
    return (strength + fsum(values)) / (strength + len(values))

def likelihood_ratio(sensitivity, false_positive, detected):
    """Conditional diagnostic strength; None for undefined 0/0.
    Parameters must come from an external calibration or explicit scenario.
    """
    s, f = probability(sensitivity), probability(false_positive)
    if type(detected) is not bool:
        raise ValueError("Detection must be boolean")
    a, b = (s, f) if detected else (1-s, 1-f)
    return a / b if b else (float("inf") if a else None)

def prediction_diagnostics(pairs):
    """Unique independently resolved forecasts supplied by caller.
    Input pairs: probability, binary outcome. Bias = forecast minus outcome.
    """
    errors = []
    for p, y in pairs:
        if type(y) not in (int, bool) or y not in (0, 1):
            raise ValueError("Binary resolved outcome required")
        errors.append(probability(p) - y)
    n = len(errors)
    if not n:
        return {"n": 0, "bias": None, "brier": None, "rmse": None}
    brier = fsum(e*e for e in errors) / n
    return {"n": n, "bias": fsum(errors)/n, "brier": brier, "rmse": sqrt(brier)}

def effective_sample_size(weights):
    """Kish ESS for independent units only; not a dependence correction."""
    values = list(weights)
    if not values or any(not isfinite(w) or w <= 0 for w in values):
        raise ValueError("Positive finite weights required")
    scale = max(values)
    normalized = [w/scale for w in values]
    return fsum(normalized)**2 / fsum(w*w for w in normalized)

def provenance_groups(records):
    """Group evidence IDs sharing any known original source, transitively.
    records maps evidence ID to iterable of original source IDs, or None.
    Unknown provenance is reported separately, never counted as independent.
    Distinct groups are candidates for independence, not proof of it.
    """
    groups = []
    unknown = []
    for evidence_id, origins in sorted(records.items()):
        if isinstance(origins, str):
            raise ValueError("Origins must be a collection of IDs")
        roots = set(origins or ())
        if any(not isinstance(x, str) or not x.strip() for x in roots):
            raise ValueError("Invalid origin ID")
        if not roots:
            unknown.append(evidence_id)
            continue
        members = {evidence_id}
        remaining = []
        for old_roots, old_members in groups:
            if roots & old_roots:
                roots |= old_roots
                members |= old_members
            else:
                remaining.append((old_roots, old_members))
        groups = remaining + [(roots, members)]
    return {"groups": sorted([sorted(members) for _, members in groups]),
            "unknown": unknown}
