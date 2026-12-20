"""Exercise the installed pytest entry point and its browser-free fixtures."""

from pathlib import Path


def test_plugin_is_discovered(pytestconfig):
    assert pytestconfig.pluginmanager.hasplugin("playwright")


def test_base_url_fixture(base_url):
    assert base_url == "http://example.invalid"


def test_browser_type_fixture_starts_driver(browser_name, browser_type):
    assert browser_name == "chromium"
    assert browser_type.name == "chromium"


def test_output_directory_is_writable(output_path):
    directory = Path(output_path)
    directory.mkdir(parents=True, exist_ok=True)
    artifact = directory / "fixture-smoke.txt"
    artifact.write_text("installed plugin fixture works", encoding="utf-8")
    assert artifact.read_text(encoding="utf-8") == "installed plugin fixture works"
