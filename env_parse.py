import sys, argparse, re, os

def parse_env(text):
    env = {}
    for line in text.split("\n"):
        line = line.strip()
        if not line or line.startswith("#"): continue
        m = re.match(r"([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)", line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
                val = val[1:-1]
            env[key] = val
    return env

def main():
    p = argparse.ArgumentParser(description=".env file parser")
    sub = p.add_subparsers(dest="cmd")
    r = sub.add_parser("read")
    r.add_argument("file", default=".env", nargs="?")
    r.add_argument("-k", "--key")
    sub.add_parser("export").add_argument("file", default=".env", nargs="?")
    sub.add_parser("json").add_argument("file", default=".env", nargs="?")
    args = p.parse_args()
    if args.cmd in ("read", "export", "json"):
        text = open(args.file).read()
        env = parse_env(text)
        if args.cmd == "read":
            if hasattr(args, "key") and args.key:
                print(env.get(args.key, ""))
            else:
                for k, v in env.items(): print(f"{k}={v}")
        elif args.cmd == "export":
            for k, v in env.items(): print(f"export {k}=\"{v}\"")
        elif args.cmd == "json":
            import json; print(json.dumps(env, indent=2))
    else:
        p.print_help()

if __name__ == "__main__":
    main()
