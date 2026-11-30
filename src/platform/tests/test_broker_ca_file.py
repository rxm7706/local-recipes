"""An unreadable or empty CA file is not a trust source."""

from config.broker_tls import _readable_file


def test_an_empty_ca_file_is_not_readable(tmp_path) -> None:
    bundle = tmp_path / "empty.pem"
    bundle.write_text("", encoding="utf-8")
    assert _readable_file(str(bundle)) is None


def test_a_garbage_ca_file_is_not_readable(tmp_path) -> None:
    bundle = tmp_path / "garbage.pem"
    bundle.write_text("not a certificate\n", encoding="utf-8")
    assert _readable_file(str(bundle)) is None
