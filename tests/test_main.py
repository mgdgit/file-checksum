import hashlib
from pathlib import Path

from file_checksum.checksum import checksum

# "tmp_path" crea archivos en una carpeta temporal para verificar que la función funciona correctamente durante el test.
# "monkeypatch" permite al programa moverse entre directorios durante el test.
# "target" es el nombre del archivo que se crea durante el test y "parent" el nombre de la carpeta temporal.

def _sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _hash_file_path_for_target(target: Path) -> Path:
    # Matches current app contract: "<input_file_name>_current_hash.txt"
    return target.parent / f"{target.name}_current_hash.txt"


def test_missing_input_file_prints_error(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    checksum("missing.txt")

    out = capsys.readouterr().out
    assert "That file doesn't exist." in out


def test_first_run_bootstraps_current_hash_file(tmp_path, monkeypatch, capsys):
    data = b"hello-first-run"
    target = tmp_path / "target.txt"
    target.write_bytes(data)

    monkeypatch.chdir(tmp_path)
    checksum(target.name)
    hash_file = _hash_file_path_for_target(target)

    capsys.readouterr()
    assert hash_file.read_text(encoding="utf-8") == _sha256_hex(data)


def test_same_hash_prints_still_same(tmp_path, monkeypatch, capsys):
    data = b"unchanged data"
    target = tmp_path / "target.txt"
    target.write_bytes(data)
    hash_file = _hash_file_path_for_target(target)
    hash_file.write_text(_sha256_hex(data), encoding="utf-8")

    monkeypatch.chdir(tmp_path)
    checksum(target.name)

    out = capsys.readouterr().out
    assert "The file is still the same." in out


def test_modified_file_updates_hash(tmp_path, monkeypatch, capsys):
    target = tmp_path / "target.txt"
    target.write_bytes(b"new-content")
    old_hash = _sha256_hex(b"old-content")
    hash_file = _hash_file_path_for_target(target)
    hash_file.write_text(old_hash, encoding="utf-8")

    monkeypatch.chdir(tmp_path)
    checksum(target.name)

    out = capsys.readouterr().out
    assert "The file has been modified!" in out
    assert hash_file.read_text(encoding="utf-8") == _sha256_hex(b"new-content")


def test_trailing_newline_in_hash_file_is_ignored(tmp_path, monkeypatch, capsys):
    data = b"same-content"
    target = tmp_path / "target.txt"
    target.write_bytes(data)
    hash_file = _hash_file_path_for_target(target)
    hash_file.write_text(_sha256_hex(data) + "\n", encoding="utf-8")

    monkeypatch.chdir(tmp_path)
    checksum(target.name)

    out = capsys.readouterr().out
    assert "The file is still the same." in out
