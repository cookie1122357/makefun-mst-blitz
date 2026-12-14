import os
def main():
    f = os.listdir('/input')[0]
    toks = open('/input/' + f, 'rb').read().split()
    n = int(toks[0])
    if n == 1:
        ans = 0
    elif len(toks) > 120 * n and n <= 2000:
        # dense: matrix Prim; m > 40n  <=>  len(toks) = 2+3m > 120n
        INF = 1 << 62
        mat = [[INF] * n for _ in range(n)]
        it = map(int, toks); next(it); next(it)
        for u, v, w in zip(it, it, it):
            if w < mat[u][v]:
                mat[u][v] = w; mat[v][u] = w
        dist = [INF] * n; dist[0] = 0
        used = bytearray(n); total = 0; ans = -1
        for _ in range(n):
            d = min(dist); u = dist.index(d)
            if d >= INF:
                break
            used[u] = 1; dist[u] = INF; total += d
            row = mat[u]
            for v in range(n):
                w = row[v]
                if w < dist[v] and not used[v]:
                    dist[v] = w
        else:
            ans = total
    else:
        sample = toks[4:904:3]
        it = map(int, toks)
        next(it)
        next(it)
        parent = list(range(n))
        size = [1] * n
        total=0
        rem=n-1
        if sample and 5 * sum(len(t) == 1 for t in sample) >= len(sample):
            buckets = [[] for _ in range(10)]
            over = []
            for u, v, w in zip(it, it, it):
                if w < 10:
                    buckets[w].append(u << 16 | v)
                else:
                    over.append(w << 32 | u << 16 | v)
            over.sort()
            for w in range(10):
                for e in buckets[w]:
                    u = e >> 16
                    v = e & 65535
                    ru = parent[u]
                    if ru != u:
                        while parent[ru] != ru:
                            ru = parent[ru]
                        parent[u] = ru
                    rv = parent[v]
                    if rv != v:
                        while parent[rv] != rv:
                            rv = parent[rv]
                        parent[v] = rv
                    if ru != rv:
                        if size[ru] < size[rv]:
                            ru, rv = rv, ru
                        parent[rv] = ru
                        size[ru] += size[rv]
                        total += w
                        rem -= 1
                        if not rem:
                            break
                if not rem:
                    break
            if rem:
                for e in over:
                    u = e >> 16 & 65535
                    v = e & 65535
                    ru = parent[u]
                    if ru != u:
                        while parent[ru] != ru:
                            ru = parent[ru]
                        parent[u] = ru
                    rv = parent[v]
                    if rv != v:
                        while parent[rv] != rv:
                            rv = parent[rv]
                        parent[v] = rv
                    if ru != rv:
                        if size[ru] < size[rv]:
                            ru, rv = rv, ru
                        parent[rv] = ru
                        size[ru] += size[rv]
                        total += e >> 32
                        rem -= 1
                        if not rem:
                            break
        else:
            s = n.bit_length()
            ss = s + s
            mask = (1 << s) - 1
            edges = [w << ss | u << s | v for u, v, w in zip(it, it, it)]
            edges.sort()
            for e in edges:
                u = e >> s & mask
                v = e & mask
                ru = parent[u]
                if ru != u:
                    while parent[ru] != ru:
                        ru = parent[ru]
                    parent[u] = ru
                rv = parent[v]
                if rv != v:
                    while parent[rv] != rv:
                        rv = parent[rv]
                    parent[v] = rv
                if ru != rv:
                    if size[ru] < size[rv]:
                        ru, rv = rv, ru
                    parent[rv] = ru
                    size[ru] += size[rv]
                    total += e >> ss
                    rem -= 1
                    if not rem:
                        break
        ans = total if not rem else -1
    open('/output/' + f[:-2] + 'out', 'w').write(str(ans))
main()
# Kruskal bucket/packed-sort paths; dense graphs take matrix Prim
# grind2: dense gate m>40n, no measured regression elsewhere
