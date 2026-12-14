"""Export the packaged library for independent reading: python operations/Sync-Library.py."""

import hashlib
import json
import posixpath
import re
import shutil
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "backend/app/modules/framework_library/content"
DEST = ROOT / "biblioteca"
LINK = re.compile(r"(!?\[[^\]]*\])\(([^)]+)\)")


def main():
    index = json.loads((CONTENT / "manifest.json").read_text(encoding="utf-8"))
    documents = index["documents"]
    paths = {d["source_path"]: f"{d['language']}/{d['id'][3:]}.md" for d in documents}
    assets = {a["source_path"]: f"assets/{a['id']}.png" for a in index["assets"]}
    DEST.mkdir(exist_ok=True)
    for asset in assets.values():
        (DEST / asset).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(CONTENT / asset, DEST / asset)
    shutil.copyfile(CONTENT / "LICENSE", DEST / "LICENSE")
    exported = []
    for document in documents:
        destination = paths[document["source_path"]]
        source = CONTENT / "documents" / f"{document['id']}.md"
        data = source.read_bytes()
        assert hashlib.sha256(data).hexdigest() == document["sha256"], source

        def rewrite(match, document=document, destination=destination):
            label, href = match.groups()
            url = urlsplit(href.replace("\\", "/"))
            if url.scheme or url.netloc or not url.path:
                return match.group()
            path = unquote(url.path)
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(document["source_path"]), path))
            target = paths.get(resolved) or paths.get(path) or assets.get(resolved)
            if target is None and label.startswith("!"):
                target = next((v for k, v in assets.items() if posixpath.basename(k) == posixpath.basename(path)), None)
            if target is None:
                raise ValueError(f"Unresolved library link: {document['id']}: {href}")
            relative = posixpath.relpath(target, posixpath.dirname(destination))
            return f"{label}({relative}{'#' + url.fragment if url.fragment else ''})"

        markdown = LINK.sub(rewrite, data.decode("utf-8"))
        output = DEST / destination
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(markdown, encoding="utf-8", newline="\n")
        exported.append({**document, "path": destination, "source_sha256": document["sha256"], "sha256": hashlib.sha256(output.read_bytes()).hexdigest()})
    lines = [
        "# Biblioteca SAPO / SAPO Library", "",
        "Documentação pronta para ler no GitHub ou copiar separadamente. Não é necessário instalar ou executar a aplicação.", "",
        "Ready to read on GitHub or copy independently. No application installation is required.", "",
        "## Acesso rápido / Quick links", "",
        "| Conteúdo / Content | Português | English |", "|---|---|---|",
        "| Questionário completo / Full questionnaire | [73 questões](pt-BR/maturity-questions.md) | [73 questions](en/maturity-questions.md) |",
        "| Pontuação e interpretação / Scoring and interpretation | [Guia completo](pt-BR/scoring-and-interpretation.md) | [Complete guide](en/scoring-and-interpretation.md) |",
        "| Indicadores / Indicators | [Indicadores e cobertura](pt-BR/campaign-indicators.md) | [Indicators and coverage](en/campaign-indicators.md) |", "",
        "| Catálogo de 48 indicadores / Catalog of 48 indicators | [Fórmulas, unidades e direção](pt-BR/indicator-catalog.md) | [Formulas, units and direction](en/indicator-catalog.md) |", "",
    ]
    for category in index["categories"]:
        lines.extend([f"## {category['titles']['pt-BR']} / {category['titles']['en']}", "", "| Português | English |", "|---|---|"])
        for doc in documents:
            if doc["language"] != "pt-BR" or doc["category_id"] != category["id"]:
                continue
            english = next(d for d in documents if d["id"] == "en-" + doc["id"][3:])
            lines.append(f"| [{doc['title']}]({paths[doc['source_path']]}) | [{english['title']}]({paths[english['source_path']]}) |")
        lines.append("")
    lines.extend([
        "## Origem e manutenção / Provenance and maintenance", "",
        f"Edição / Edition: `{index['library_version']}` · {len(documents)} documentos / documents.", "",
        "Os textos do framework oficial e os guias locais da aplicação são identificados no [manifesto](manifest.json). Os guias locais são orientações adaptáveis; critérios propostos não equivalem a metodologia oficial publicada. Links foram ajustados para esta pasta; `source_sha256` preserva a integridade da fonte e `sha256` identifica a cópia de leitura.", "",
        "Official framework texts and local application guides are identified in the [manifest](manifest.json). Local guides are adaptable guidance; proposed criteria are not an officially published methodology. Links are adapted for this folder; source and reading-copy hashes are recorded separately.", "",
        "Licença / License: [MIT](LICENSE). Imagens em / Images in `assets/`.", "",
        "Manutenção no projeto completo / Maintenance in the full project: `python operations/Sync-Library.py`. A aplicação usa a edição empacotada em `backend/app/modules/framework_library/content/`; a exportação não exige dependências externas.", "",
    ])
    (DEST / "README.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    (DEST / "manifest.json").write_text(json.dumps({**index, "documents": exported}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    for markdown in DEST.rglob("*.md"):
        for _, href in LINK.findall(markdown.read_text(encoding="utf-8")):
            url = urlsplit(href)
            if not url.scheme and not url.netloc and url.path:
                assert (markdown.parent / unquote(url.path)).is_file(), (markdown, href)
    print(f"Exported {len(documents)} documents; all local links and source hashes verified.")


if __name__ == "__main__":
    main()
