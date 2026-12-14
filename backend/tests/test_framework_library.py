import hashlib

from fastapi.testclient import TestClient

from app.main import app

PROGRAM_GUIDES = {
    "program-planning", "phishing-campaigns", "training-campaigns",
    "campaign-indicators", "risk-interpretation", "program-review",
}

def test_offline_documents_and_provenance():
    with TestClient(app) as client:
        index = client.get("/api/v1/framework-library").json()
        assert len(index["documents"]) == 50
        assert index["library_version"] == "library-v10"
        assert len(index["commit"]) == 40
        for item in index["documents"]:
            response = client.get(f"/api/v1/framework-library/{item['id']}")
            assert response.status_code == 200
            markdown = response.json()["markdown"]
            # Files copied byte-for-byte; verify content including original newlines.
            assert hashlib.sha256(markdown.encode()).hexdigest() == item["sha256"]
            if item["origin"] == "framework":
                assert response.json()["source_url"].startswith(index["repository"])
                assert response.json()["commit"] == index["commit"]
            else:
                assert response.json()["source_url"] is None
                assert response.json()["commit"] is None
                assert item["version"] == (
                    "risk-guides-v1"
                    if item["id"].endswith("-risk-scoring")
                    else "indicator-catalog-v1"
                    if item["id"].endswith("-indicator-catalog")
                    else "assessment-reference-guides-v1"
                    if item["id"][3:] in {"maturity-questions", "scoring-and-interpretation"}
                    else "program-guides-v1"
                    if item["id"][3:] in PROGRAM_GUIDES
                    else "maturity-guides-v1"
                    if item["category_id"] == "maturity-assessment"
                    else "campaign-guides-v2"
                    if item["id"].endswith("-awareness-campaigns")
                    else "policy-campaign-guides-v1"
                )
        assert (
            "Permission is hereby granted"
            in client.get("/api/v1/framework-library/license").json()["text"]
        )


def test_unlisted_files_are_not_exposed():
    with TestClient(app) as client:
        assert client.get("/api/v1/framework-library/config.py").status_code == 404
        assert client.get("/api/v1/framework-library/..%2F..%2F.env").status_code == 404
        asset = client.get("/api/v1/framework-library/assets/lifecycle-flow")
        assert asset.status_code == 200
        assert asset.headers["content-type"] == "image/png"
        assert asset.content.startswith(b"\x89PNG")
        index = client.get("/api/v1/framework-library").json()
        for asset in index["assets"]:
            response = client.get(f"/api/v1/framework-library/assets/{asset['id']}")
            assert response.status_code == 200
            assert response.headers["content-type"] == "image/png"
            assert response.content.startswith(b"\x89PNG")
            if "sha256" in asset:
                assert hashlib.sha256(response.content).hexdigest() == asset["sha256"]
        assert client.get("/api/v1/framework-library/assets/not-listed").status_code == 404


def test_categories_translations_and_local_guide_links():
    import posixpath
    import re
    from pathlib import PurePosixPath

    with TestClient(app) as client:
        index = client.get("/api/v1/framework-library").json()
        documents = index["documents"]
        assert [c["id"] for c in index["categories"]] == [
            "start-here",
            "maturity-assessment",
            "policies",
            "campaigns",
            "indicators",
        ]
        for category in index["categories"]:
            assert set(category["titles"]) == {"pt-BR", "en"}
        paths = {item["source_path"] for item in documents}
        for language, prefix in [("pt-BR", "pt"), ("en", "en")]:
            rows = [item for item in documents if item["language"] == language]
            assert len([item for item in rows if item["category_id"] == "start-here"]) == 4
            guides = [item for item in rows if item["category_id"] == "maturity-assessment"]
            assert len(guides) == 9
            assert {d["id"] for d in guides} >= {
                prefix + "-assessment-management",
                prefix + "-maturity-questions",
                prefix + "-scoring-and-interpretation",
            }
            campaigns = [item for item in rows if item["category_id"] == "campaigns"]
            assert len(campaigns) == 5 and campaigns[0]["id"] == prefix + "-awareness-campaigns"
            policies = [item for item in rows if item["category_id"] == "policies"]
            assert len(policies) == 2
            indicators = [item for item in rows if item["category_id"] == "indicators"]
            assert len(indicators) == 5
            assert any(item["id"] == prefix + "-indicator-catalog" for item in indicators)
            assert {item["id"][3:] for item in rows if item["version"] == "program-guides-v1"} == PROGRAM_GUIDES
            for item in guides + campaigns + policies + indicators:
                paired = item["id"].replace(
                    prefix + "-", ("en" if prefix == "pt" else "pt") + "-", 1
                )
                assert any(d["id"] == paired for d in documents)
                markdown = client.get(f"/api/v1/framework-library/{item['id']}").json()["markdown"]
                links = re.findall(r"\]\(([^)]+\.md)\)", markdown)
                assert links
                for link in links:
                    assert posixpath.normpath(str(PurePosixPath(item["source_path"]).parent / link)) in paths
                images = re.findall(r"!\[[^]]*\]\(([^)]+)\)", markdown)
                for link in images:
                    path = str(PurePosixPath(item["source_path"]).parent / link)
                    assert any(asset["source_path"] == path for asset in index["assets"])
