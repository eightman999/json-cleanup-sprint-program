import os

TEXT = 'const chunks=[];process.stdin.on("data",c=>chunks.push(c)).on("end",()=>{const rows=JSON.parse(Buffer.concat(chunks).toString("utf8")||"[]");const first=new Map();for(const r of rows)if(!first.has(r.id))first.set(r.id,r);process.stdout.write(JSON.stringify([...first.values()].sort((a,b)=>a.id-b.id)));});'

def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
