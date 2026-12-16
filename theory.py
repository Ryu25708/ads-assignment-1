from __future__ import annotations

import hashlib
import json
from pathlib import Path


def get_student_params(student_id: str) -> dict[str, int]:
    """Generate deterministic proof coefficients personalized to student_id.

    Do NOT modify this function. The autograder uses the same formula
    with the student_id from student.json to verify your witnesses.
    """
    cleaned = str(student_id).strip()
    digest = int(hashlib.sha256(cleaned.encode("utf-8")).hexdigest(), 16)
    return {
        # Big-O: t_O(n) = a1 * n^2 + b1 * n + d1 in O(n^2)
        "a1": 3 + (digest % 7),
        "b1": 10 + ((digest >> 4) % 5) * 5,
        "d1": 20 + ((digest >> 8) % 6) * 20,
        # Big-Omega: t_Omega(n) = a2 * n^3 - b2 * n^2 in Omega(n^3)
        "a2": 3 + ((digest >> 12) % 6),
        "b2": 6 + ((digest >> 16) % 5) * 4,
        # Big-Theta: t_Theta(n) = a3 * n^2 - b3 * n + d3 in Theta(n^2)
        "a3": 2 + ((digest >> 20) % 5),
        "b3": 4 + ((digest >> 24) % 5) * 2,
        "d3": 2 + ((digest >> 28) % 5) * 2,
    }


# ==============================================================================
# Part 2A: Tight Big-O Classification of Code Snippets (1 Point)
# ==============================================================================
# Allowed answers: "O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)",
#                  "O(n^3)", "O(2^n)"
#
# snippet_1:
#     total = 0
#     for i in range(n):
#         for j in range(200):
#             total += i + j
#
# snippet_2:
#     k = 1
#     steps = 0
#     while k < n:
#         k *= 3
#         steps += 1
#
# snippet_3:
#     total = 0
#     for i in range(n):
#         m = n
#         while m > 1:
#             total += 1
#             m //= 2
#
# snippet_4:
#     total = 0
#     for i in range(n):
#         for j in range(i, n, 2):
#             total += 1
#
# snippet_5:
#     total = 0
#     for i in range(n):
#         for j in range(i, n):
#             for k in range(j, n):
#                 total += 1


def snippet_complexities() -> dict[str, str]:
    """Return a dict mapping 'snippet_1'..'snippet_5' to their tight Big-O class."""
    return {
        "snippet_1": "O(n)",        # inner loop is a constant 200 iterations
        "snippet_2": "O(log n)",    # k triples each step -> log_3(n) steps
        "snippet_3": "O(n log n)",  # n iterations x log2(n) halvings
        "snippet_4": "O(n^2)",      # sum of (n-i)/2 ~ n^2/4
        "snippet_5": "O(n^3)",      # ~ n^3/6 triples
    }


# ==============================================================================
# Part 2B: Formal Asymptotic Witness Proofs — Personalized to Your Student ID
# ==============================================================================
# Witnesses are derived from the personalized coefficients (read from
# student.json), so they stay valid for whichever student_id is used.


def _load_params() -> dict[str, int]:
    try:
        data = json.loads(
            (Path(__file__).resolve().parent / "student.json").read_text(encoding="utf-8")
        )
        sid = str(data.get("student_id", "")).strip()
        if sid and "REPLACE" not in sid:
            return get_student_params(sid)
    except Exception:
        pass
    # Fallback: worst-case coefficients, valid for every possible student ID.
    return {"a1": 9, "b1": 30, "d1": 120, "a2": 3, "b2": 22, "a3": 2, "b3": 12, "d3": 10}


def _ceil_div(x: int, y: int) -> int:
    return -(-x // y)


def big_o_witness() -> tuple[float, int]:
    """a1 n^2 + b1 n + d1 <= (a1 + b1 + d1) n^2 for all n >= 1."""
    p = _load_params()
    return (float(p["a1"] + p["b1"] + p["d1"]), 1)


def big_omega_witness() -> tuple[float, int]:
    """With c = a2/2: a2 n^3 - b2 n^2 >= (a2/2) n^3  <=>  n >= 2*b2/a2."""
    p = _load_params()
    return (p["a2"] / 2, max(1, _ceil_div(2 * p["b2"], p["a2"])))


def big_theta_witness() -> tuple[float, float, int]:
    """Returns (c1, c2, n0) with c2*n^2 <= t(n) <= c1*n^2 for n >= n0.

    Upper: a3 n^2 - b3 n + d3 <= (a3 + d3) n^2 for n >= 1.
    Lower: with c2 = a3/2, need (a3/2) n^2 >= b3 n  <=>  n >= 2*b3/a3.
    """
    p = _load_params()
    return (
        float(p["a3"] + p["d3"]),
        p["a3"] / 2,
        max(1, _ceil_div(2 * p["b3"], p["a3"])),
    )


def _print_personalized_equations() -> None:
    student_file = Path(__file__).resolve().parent / "student.json"
    try:
        data = json.loads(student_file.read_text(encoding="utf-8"))
        student_id = str(data.get("student_id", "")).strip()
    except Exception as exc:
        print(f"Could not read student.json: {exc}")
        return

    if not student_id or "REPLACE" in student_id:
        print("Please update student.json with your real student_id first.")
        return

    p = get_student_params(student_id)
    print(f"Personalized Asymptotic Equations for Student ID: {student_id}")
    print("-" * 60)
    print(f"1. Big-O:     t_O(n)     = {p['a1']}n^2 + {p['b1']}n + {p['d1']}   in O(n^2)")
    print(f"2. Big-Omega: t_Omega(n) = {p['a2']}n^3 - {p['b2']}n^2          in Omega(n^3)")
    print(f"3. Big-Theta: t_Theta(n) = {p['a3']}n^2 - {p['b3']}n + {p['d3']}   in Theta(n^2)")


if __name__ == "__main__":
    _print_personalized_equations()
