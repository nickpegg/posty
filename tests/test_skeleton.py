from pathlib import Path

from click.testing import CliRunner
from pytest import MonkeyPatch

from posty.cli import cli


def test_build_starter_site(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    runner = CliRunner()
    runner.invoke(cli, ["init"], catch_exceptions=False)
    config = Path("config.yml")
    config.write_text(
        config.read_text()
        .replace("http://example.org/", "https://example.org/blog/")
        .replace("My website", "Notes & News")
    )
    runner.invoke(cli, ["build"], catch_exceptions=False)

    output = Path("build")
    index = (output / "index.html").read_text()
    assert "Notes &amp; News" in index
    assert 'href="https://example.org/blog/new-page/"' in index
    assert 'href="https://example.org/blog/1970/01/new-post/"' in index
    assert "the rest of the post" not in index
    assert "New Post" in (output / "tag/tag1/index.html").read_text()
    post = (output / "1970/01/new-post/index.html").read_text()
    assert "the rest of the post" in post
    assert 'href="https://example.org/blog/tag/tag1/"' in post
    page = (output / "new-page/index.html").read_text()
    assert "This is your new page" in page
