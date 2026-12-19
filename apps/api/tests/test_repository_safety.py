from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
FORBIDDEN = ("93.152.221.74", "191.217.233.4", "43.228.157.68", "ipscan", "PANEL_URL", "/tmp/.svc")


def test_no_untrusted_downloader_in_dockerfiles():
    dockerfiles = sorted(REPO_ROOT.glob("**/Dockerfile"))
    assert dockerfiles, "no se encontraron Dockerfiles"
    for path in dockerfiles:
        text = path.read_text(encoding="utf-8")
        for marker in FORBIDDEN:
            assert marker not in text, f"{path}: contiene {marker}"
