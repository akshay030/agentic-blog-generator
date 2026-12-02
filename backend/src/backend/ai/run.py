from datetime import date
from typing import Optional
from backend.ai.graph import app
from backend.ai.schemas import Plan

def run(topic: str, as_of: Optional[str] = None):
    if as_of is None:
        as_of = date.today().isoformat()

    out = app.invoke(
        {
            "topic": topic,
            "mode": "",
            "needs_research": False,
            "queries": [],
            "evidence": [],
            "plan": None,
            "as_of": as_of,
            "recency_days": 7,   # router may overwrite
            "sections": [],
            "final": "",
        }
    )

    # plan: Plan = out["plan"]
    # print("\n" + "=" * 100)
    # print("TOPIC:", topic)
    # print("AS_OF:", out.get("as_of"), "RECENCY_DAYS:", out.get("recency_days"))
    # print("MODE:", out.get("mode"))
    # print("BLOG_KIND:", plan.blog_kind)
    # print("NEEDS_RESEARCH:", out.get("needs_research"))
    # print("QUERIES:", (out.get("queries") or [])[:6])
    # print("EVIDENCE_COUNT:", len(out.get("evidence", [])))
    # if out.get("evidence"):
    #     print("EVIDENCE_SAMPLE:", [e.model_dump() for e in out["evidence"][:2]])
    # print("TASKS:", len(plan.tasks))
    # print("SAVED_MD_CHARS:", len(out.get("final", "")))
    # print("=" * 100 + "\n")

    return out


if __name__ == "__main__":
    run("Write a blog on python")