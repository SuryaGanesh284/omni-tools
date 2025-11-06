from src.alert_config.export_import import export_config, import_config
import os
def test_roundtrip_json(tmp_path):
    cfg = {"alert": {"name": "foo", "enabled": True, "rules": [{"r":1}]}}
    p = tmp_path / "cfg.json"
    export_config(cfg, str(p), "json")
    got = import_config(str(p), "json")
    assert got == cfg
def test_roundtrip_yaml(tmp_path):
    import pytest
    cfg = {"a":1,"b":[1,2,3]}
    p = tmp_path / "cfg.yaml"
    try:
        export_config(cfg, str(p), "yaml")
    except RuntimeError:
        pytest.skip("PyYAML not installed")
    got = import_config(str(p), "yaml")
    assert got == cfg
def test_roundtrip_toml(tmp_path):
    import pytest
    cfg = {"title":"t","owner":{"name":"o"}}
    p = tmp_path / "cfg.toml"
    try:
        export_config(cfg, str(p), "toml")
    except RuntimeError:
        pytest.skip("toml not installed")
    got = import_config(str(p), "toml")
    assert got == cfg
