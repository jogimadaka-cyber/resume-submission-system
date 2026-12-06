"""Skill matching engine for the Resume Submission System."""

from typing import Dict, Iterable, List


def normalize_skills(skills: Iterable[str]) -> List[str]:
    """Normalize and deduplicate skill tokens while preserving lowercase order."""
    seen = set()
    normalized = []
    for skill in skills:
        cleaned = skill.strip().lower()
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            normalized.append(cleaned)
    return normalized


def calculate_skill_match(
    candidate_skills: Iterable[str],
    required_skills: Iterable[str],
    shortlist_threshold: float = 70.0,
) -> Dict[str, object]:
    """Compute Match Percentage = (Matched Skills / Total Required Skills) * 100."""
    req_list = normalize_skills(required_skills)
    cand_set = set(normalize_skills(candidate_skills))

    if not req_list:
        return {
            "required_count": 0,
            "matched_count": 0,
            "missing_count": 0,
            "matched_skills": [],
            "missing_skills": [],
            "match_percentage": 0.0,
            "recommended_status": "Submitted",
        }

    matched = [s for s in req_list if s in cand_set]
    missing = [s for s in req_list if s not in cand_set]
    percentage = round((len(matched) / len(req_list)) * 100.0, 2)
    status = "Shortlisted" if percentage >= shortlist_threshold else "Under Review"

    return {
        "required_count": len(req_list),
        "matched_count": len(matched),
        "missing_count": len(missing),
        "matched_skills": matched,
        "missing_skills": missing,
        "match_percentage": percentage,
        "recommended_status": status,
    }


def extract_skills_from_text(resume_text: str, skill_vocabulary: Iterable[str]) -> List[str]:
    """Extract known skills present in candidate resume text."""
    lowered = resume_text.lower()
    return [skill for skill in normalize_skills(skill_vocabulary) if skill in lowered]
