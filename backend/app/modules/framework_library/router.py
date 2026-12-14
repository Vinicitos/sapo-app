from fastapi import APIRouter, HTTPException
from fastapi.responses import Response

from app.modules.framework_library.content import content_root, manifest

router = APIRouter(prefix="/framework-library", tags=["Framework library"])


@router.get("")
def library_index():
    return manifest()


@router.get("/license")
def license_text():
    return {
        "license": "MIT",
        "text": content_root().joinpath("LICENSE").read_text(encoding="utf-8"),
    }


@router.get("/assets/{asset_id}")
def library_asset(asset_id: str):
    # Only these packaged files are readable; user input never becomes a path.
    assets = {
        "lifecycle-flow": "assets/lifecycle-flow.png",
        "campaign-creation-pt": "assets/campaign-creation-pt.png",
        "campaign-creation-en": "assets/campaign-creation-en.png",
    }
    path = assets.get(asset_id)
    if path is None:
        raise HTTPException(404, "Imagem não disponível na biblioteca local")
    return Response(
        content=content_root().joinpath(path).read_bytes(),
        media_type="image/png",
    )


@router.get("/{document_id}")
def document(document_id: str):
    index = manifest()
    entry = next((item for item in index["documents"] if item["id"] == document_id), None)
    if entry is None:
        raise HTTPException(404, "Documento não encontrado na biblioteca local")
    # Only IDs in the packaged manifest can select a file. No user-supplied path is read.
    return {
        **entry,
        "commit": index["commit"] if entry.get("origin") == "framework" else None,
        "markdown": content_root()
        .joinpath(f"documents/{entry['id']}.md")
        .read_bytes()
        .decode("utf-8"),
    }
