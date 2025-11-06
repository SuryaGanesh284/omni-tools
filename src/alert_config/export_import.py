import json
try:
    import yaml
except Exception:
    yaml = None
try:
    import toml
except Exception:
    toml = None

def export_config(config: dict, path: str, fmt: str):
    fmt = fmt.lower()
    if fmt == "json":
        with open(path, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
    elif fmt in ("yaml", "yml"):
        if yaml is None:
            raise RuntimeError("PyYAML not installed")
        with open(path, "w", encoding="utf-8") as f:
            yaml.safe_dump(config, f, sort_keys=False)
    elif fmt == "toml":
        if toml is None:
            raise RuntimeError("toml not installed")
        with open(path, "w", encoding="utf-8") as f:
            f.write(toml.dumps(config))
    else:
        raise ValueError("unsupported format")

def import_config(path: str, fmt: str=None):
    if fmt is None:
        if path.lower().endswith(".json"):
            fmt = "json"
        elif path.lower().endswith((".yaml", ".yml")):
            fmt = "yaml"
        elif path.lower().endswith(".toml"):
            fmt = "toml"
        else:
            raise ValueError("cannot infer format, pass fmt")
    fmt = fmt.lower()
    if fmt == "json":
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    elif fmt in ("yaml","yml"):
        if yaml is None:
            raise RuntimeError("PyYAML not installed")
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    elif fmt == "toml":
        if toml is None:
            raise RuntimeError("toml not installed")
        with open(path, "r", encoding="utf-8") as f:
            return toml.loads(f.read())
    else:
        raise ValueError("unsupported format")
