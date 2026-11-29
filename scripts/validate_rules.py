from pathlib import Path
import sys
import yaml

ROOT = Path(".")
errors = []
checked = 0

def check_list(path, client):
    global checked
    seen = set()
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        fields = [part.strip() for part in line.split(",")]
        if len(fields) < 2 or not fields[0] or not fields[1]:
            errors.append(f"{path}:{number}: malformed rule")
            continue
        allowed = {"HOST", "HOST-SUFFIX", "DOMAIN", "DOMAIN-SUFFIX"} if client == "QuantumultX" else {"DOMAIN", "DOMAIN-SUFFIX"}
        if fields[0] not in allowed:
            errors.append(f"{path}:{number}: unsupported rule type {fields[0]} for {client}")
        key = (fields[0], fields[1].lower())
        if key in seen:
            errors.append(f"{path}:{number}: duplicate rule {fields[0]},{fields[1]}")
        seen.add(key)
    checked += 1

def check_yaml(path):
    global checked
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path}: YAML parse error: {exc}")
        return
    if not isinstance(data, dict) or not isinstance(data.get("payload"), list):
        errors.append(f"{path}: expected a YAML mapping with payload list")
        return
    seen = set()
    for number, rule in enumerate(data["payload"], 1):
        if not isinstance(rule, str):
            errors.append(f"{path}: payload item {number} is not a string")
            continue
        fields = [part.strip() for part in rule.split(",")]
        if len(fields) != 2 or fields[0] not in {"DOMAIN", "DOMAIN-SUFFIX"} or not fields[1]:
            errors.append(f"{path}: invalid domain rule at payload item {number}: {rule}")
            continue
        key = (fields[0], fields[1].lower())
        if key in seen:
            errors.append(f"{path}: duplicate rule {rule}")
        seen.add(key)
    checked += 1

for path in sorted((ROOT / "ProxyRules" / "QuantumultX").glob("*.list")):
    check_list(path, "QuantumultX")

for client in ("Shadowrocket", "Surge", "Loon"):
    for path in sorted((ROOT / "ProxyRules" / client).glob("*.list")):
        check_list(path, client)

for client in ("Clash", "Stash"):
    for path in sorted((ROOT / "ProxyRules" / client).glob("*.yaml")):
        check_yaml(path)

if errors:
    print("\n".join(errors))
    print(f"FAILED: {len(errors)} issue(s) across {checked} files")
    sys.exit(1)

print(f"OK: validated {checked} rule files; no syntax-shape errors or duplicate entries found.")
