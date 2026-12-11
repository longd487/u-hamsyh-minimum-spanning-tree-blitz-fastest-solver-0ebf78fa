import os

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    name = names[0]
    inpath = in_dir + "/" + name
    outpath = out_dir + "/" + name[:-3] + ".out"

    a = list(map(int, open(inpath, "rb").read().split()))
    n = a[0]
    m = a[1]

    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        ws = a[4::3]
        us = a[2::3]
        vs = a[3::3]
        parent = list(range(n))
        size = [1] * n
        p = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1
        wmin = min(ws)
        wmax = max(ws)
        if wmax - wmin <= 1024:
            # Tiny weight range: bucket edges by weight, no sort needed.
            buckets = [[] for _ in range(wmax - wmin + 1)]
            for w, u, v in zip(ws, us, vs):
                buckets[w - wmin].append((u, v))
            done = False
            for wi in range(len(buckets)):
                w = wmin + wi
                for u, v in buckets[wi]:
                    while p[u] != u:
                        p[u] = p[p[u]]
                        u = p[u]
                    ru = u
                    while p[v] != v:
                        p[v] = p[p[v]]
                        v = p[v]
                    if ru != v:
                        if sz[ru] < sz[v]:
                            ru, rv = v, ru
                        else:
                            rv = v
                        p[rv] = ru
                        sz[ru] += sz[rv]
                        total += w
                        taken += 1
                        if taken == need:
                            done = True
                            break
                if done:
                    break
            ans = total if taken == need else -1
        else:
            # Pack (w, u, v) into one int so the sort compares ints, not tuples.
            packed = sorted((w << 32) | (u << 16) | v for w, u, v in zip(ws, us, vs))
            for key in packed:
                w = key >> 32
                u = (key >> 16) & 0xFFFF
                v = key & 0xFFFF
                while p[u] != u:
                    p[u] = p[p[u]]
                    u = p[u]
                ru = u
                while p[v] != v:
                    p[v] = p[p[v]]
                    v = p[v]
                if ru != v:
                    if sz[ru] < sz[v]:
                        ru, rv = v, ru
                    else:
                        rv = v
                    p[rv] = ru
                    sz[ru] += sz[rv]
                    total += w
                    taken += 1
                    if taken == need:
                        break
            ans = total if taken == need else -1

    os.makedirs(out_dir, exist_ok=True)
    with open(outpath, "w") as f:
        f.write(str(ans))
        f.write("\n")

main()
