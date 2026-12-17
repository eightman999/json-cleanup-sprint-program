import os

TEXT = 'const fs=require("fs");const rows=JSON.parse(fs.readFileSync(0,"utf8")||"[]");const seen=new Map();for(const r of rows){if(!seen.has(r.id))seen.set(r.id,r);}console.log(JSON.stringify([...seen.values()].sort((a,b)=>a.id-b.id)));'

def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
