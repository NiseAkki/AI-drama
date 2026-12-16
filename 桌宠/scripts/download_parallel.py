import concurrent.futures
import os
import sys
import time
import urllib.request

url, dest = sys.argv[1], sys.argv[2]
workers = int(sys.argv[3]) if len(sys.argv) > 3 else 12
chunk_size = int(sys.argv[4]) if len(sys.argv) > 4 else 2 * 1024 * 1024

req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "pet-builder"})
with urllib.request.urlopen(req, timeout=30) as resp:
    total = int(resp.headers["Content-Length"])
print("total", total, flush=True)

os.makedirs(os.path.dirname(dest), exist_ok=True)
with open(dest, "wb") as f:
    f.truncate(total)

ranges = [(start, min(start + chunk_size - 1, total - 1)) for start in range(0, total, chunk_size)]

def fetch(part):
    start, end = part
    for attempt in range(1, 9):
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "pet-builder", "Range": f"bytes={start}-{end}"},
            )
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = resp.read()
            expected = end - start + 1
            if len(data) != expected:
                raise RuntimeError(f"short read {len(data)} != {expected}")
            with open(dest, "r+b") as f:
                f.seek(start)
                f.write(data)
            return start, len(data)
        except Exception as exc:
            if attempt == 8:
                raise
            print(f"retry {part} attempt {attempt}: {exc}", flush=True)
            time.sleep(min(2 * attempt, 10))

started = time.time()
done = 0
with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
    for start, n in pool.map(fetch, ranges):
        done += n
        print(f"{done}/{total} ({done / total * 100:.1f}%)", flush=True)

print("done in", round(time.time() - started, 1), "s; size", os.path.getsize(dest), flush=True)
