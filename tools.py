"""Document retrieval (Chroma) with a simple local hashing embedding."""
import hashlib, re
import chromadb

DOCS = {
    "vpn": "VPN access: reset the VPN password in the self service portal, then reconnect.",
    "leave": "Leave policy: apply for leave in the HR portal at least three days early.",
    "laptop": "Laptop issues: restart the laptop, then raise a hardware ticket with IT.",
}

def embed(text: str, size: int = 256) -> list[float]:
    vec = [0.0] * size
    for word in re.findall(r"[a-z]+", text.lower()):
        vec[int(hashlib.md5(word.encode()).hexdigest(), 16) % size] += 1.0
    norm = sum(v * v for v in vec) ** 0.5 or 1.0
    return [v / norm for v in vec]

_col = chromadb.EphemeralClient().get_or_create_collection("docs", metadata={"hnsw:space": "cosine"})
_col.upsert(ids=list(DOCS), documents=list(DOCS.values()), embeddings=[embed(d) for d in DOCS.values()])

def search(query: str, max_distance: float = 0.8) -> str | None:
    res = _col.query(query_embeddings=[embed(query)], n_results=1)
    return res["ids"][0][0] if res["distances"][0][0] <= max_distance else None
