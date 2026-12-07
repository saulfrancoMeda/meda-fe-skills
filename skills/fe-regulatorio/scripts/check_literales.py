"""Busca en un repo los textos literales exigidos por el catálogo regulatorio: python3 check_literales.py <repo> [--capas FE,Mobile,Contenido/Marca] [--min 12]"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

EXT = {".js", ".jsx", ".ts", ".tsx", ".json", ".html", ".htm", ".md", ".mdx", ".vue", ".xml", ".strings", ".arb", ".yaml", ".yml", ".txt", ".java", ".kt", ".swift", ".ftl", ".hbs", ".mustache", ".properties", ".sql", ".py"}
SKIP = {"node_modules", ".git", "dist", "build", ".next", "coverage", ".claude", ".gemini", ".agents", "vendor", "target", "Pods", ".expo"}
ENTRY = re.compile(r"^### (REG-[A-Z]+-\d+) · (.+)$")
QUOTE = re.compile(r"[\"“]([^\"”]+)[\"”]")


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"<[^>]+>|\{[^}]*\}", " ", s)
    s = re.sub(r"[^a-z0-9]+", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()


def literales(ref_dir, capas, minimo):
    out = []
    for f in sorted(Path(ref_dir).glob("*.md")):
        cur = None
        for line in f.read_text(encoding="utf-8").splitlines():
            m = ENTRY.match(line)
            if m:
                cur = {"id": m.group(1), "titulo": m.group(2), "lit": [], "capas": "", "archivo": f.name}
                out.append(cur)
            elif cur and line.startswith("- **Texto literal:**"):
                cur["lit"] += [q.strip() for q in QUOTE.findall(line) if len(norm(q)) >= minimo]
            elif cur and line.startswith("- **Aplica a:**"):
                cur["capas"] = line
    return [e for e in out if e["lit"] and any(c in e["capas"] for c in capas)]


def corpus(repo):
    docs = []
    for p in Path(repo).rglob("*"):
        if p.is_file() and p.suffix.lower() in EXT and not any(part in SKIP for part in p.parts):
            try:
                if p.stat().st_size > 3_000_000:
                    continue
                docs.append((p, norm(p.read_text(encoding="utf-8", errors="ignore"))))
            except OSError:
                continue
    return docs


def buscar(docs, repo, texto):
    n = norm(texto)
    completos = [str(p.relative_to(repo)) for p, d in docs if n in d]
    if completos:
        return "completo", completos
    frag = " ".join(n.split()[:10])
    parciales = [str(p.relative_to(repo)) for p, d in docs if len(frag) >= 20 and frag in d]
    if parciales:
        return "parcial", parciales
    return "no encontrado", []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("--capas", default="FE,Mobile,Contenido/Marca")
    ap.add_argument("--min", type=int, default=12)
    ap.add_argument("--references", default=str(Path(__file__).resolve().parent.parent / "references"))
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    docs = corpus(repo)
    entries = literales(a.references, a.capas.split(","), a.min)
    print(f"# Textos literales del catálogo en {repo.name}\n")
    print(f"Archivos analizados: {len(docs)} · Requisitos con texto literal en capas {a.capas}: {len(entries)}\n")
    print("| ID | Texto (inicio) | Resultado | Dónde |")
    print("|---|---|---|---|")
    resumen = {"completo": 0, "parcial": 0, "no encontrado": 0}
    for e in entries:
        for t in e["lit"]:
            r, files = buscar(docs, repo, t)
            resumen[r] += 1
            corto = (t[:70] + "…") if len(t) > 70 else t
            donde = ", ".join(files[:3]) + (f" (+{len(files) - 3})" if len(files) > 3 else "")
            print(f"| {e['id']} | {corto.replace('|', '/')} | {r} | {donde} |")
    print(f"\nResumen: {resumen['completo']} completos · {resumen['parcial']} parciales · {resumen['no encontrado']} no encontrados")
    print("Parcial = coincide el inicio pero no el texto íntegro. No encontrado puede deberse a texto partido entre componentes, imágenes o CMS: confirmar manualmente.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
