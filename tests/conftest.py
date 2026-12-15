import textwrap
from pathlib import Path

import pytest
from lektor.builder import Builder
from lektor.db import Database
from lektor.project import Project

PAGE_TEMPLATE = """\
<!doctype html>
<html lang="en">
<head><title>{{ this.title }}</title></head>
<body>
<h1>{{ this.title }}</h1>
{{ render_tawk() }}
</body>
</html>
"""


def write_file(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(text), encoding="utf-8")


@pytest.fixture
def project_path(tmp_path):
    root = tmp_path / "site"
    write_file(root / "test.lektorproject", "[project]\nname = Test\n")
    write_file(
        root / "models/page.ini", "[model]\nname = Page\n\n[fields.title]\ntype = string\n"
    )
    write_file(root / "templates/page.html", PAGE_TEMPLATE)
    write_file(root / "content/contents.lr", "title: Home\n")
    return root


@pytest.fixture
def write_config(project_path):
    def write(text: str) -> None:
        write_file(project_path / "configs/tawk.ini", text)

    return write


@pytest.fixture
def output_path(tmp_path):
    return tmp_path / "output"


@pytest.fixture
def messages(monkeypatch):
    """Everything the plugin reports through Lektor's reporter."""
    from lektor.reporter import reporter

    seen = []
    monkeypatch.setattr(reporter, "report_generic", lambda message: seen.append(message))
    return seen


@pytest.fixture
def build(project_path, output_path, tmp_path):
    def build():
        env = Project.from_file(str(project_path / "test.lektorproject")).make_env()
        builder = Builder(
            Database(env).new_pad(),
            str(output_path),
            buildstate_path=str(tmp_path / "buildstate"),
        )
        assert builder.build_all() == 0
        return (output_path / "index.html").read_text(encoding="utf-8")

    return build
