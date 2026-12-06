def explain(results):
    s = ""
    for result in results:
        title = result.get("title")
        bm25 = result.get("bm25")
        dense = result.get("dense")
        fused = result.get("fused")
        final = result.get("final")
        s += f"{final}. {title} (bm25 {bm25}, dense {dense}, fused {fused})\n"
    return s if len(s) != 0 else "no results"
