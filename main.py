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
        parent = list(range(n))
        size = [1] * n
        total = 0
        rem = n - 1
        sample = toks[4:904:3]
        bound = 0
        if sample and len(toks) > 9000:
            c1 = c2 = c3 = neg = 0
            for t in sample:
                lt = len(t)
                if lt <= 3:
                    c3 += 1
                    if lt <= 2:
                        c2 += 1
                        if lt == 1:
                            c1 += 1
                if t[:1] == b'-':
                    neg += 1
            if not neg and 5 * c3 >= 4 * len(sample):
                bound = 10 if 5 * c1 >= 4 * len(sample) else 100 if 5 * c2 >= 4 * len(sample) else 1000
        if bound:
            s = n.bit_length()
            mask = (1 << s) - 1
            buckets = [[] for _ in range(bound)]
            over = []
            it = map(int, toks); next(it); next(it)
            for u, v, w in zip(it, it, it):
                if 0 <= w < bound:
                    buckets[w].append(u << s | v)
                else:
                    over.append((w, u, v))
            over.sort()
            oi = 0
            while rem and oi < len(over) and over[oi][0] < 0:
                w, u, v = over[oi]; oi += 1
                ru = parent[u]
                while parent[ru] != ru:
                    ru = parent[ru]
                parent[u] = ru
                rv = parent[v]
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
            for w in range(bound):
                if not rem:
                    break
                for e in buckets[w]:
                    u = e >> s
                    v = e & mask
                    ru = parent[u]
                    while parent[ru] != ru:
                        ru = parent[ru]
                    parent[u] = ru
                    rv = parent[v]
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
            while rem and oi < len(over):
                w, u, v = over[oi]; oi += 1
                ru = parent[u]
                while parent[ru] != ru:
                    ru = parent[ru]
                parent[u] = ru
                rv = parent[v]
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
        else:
            s = n.bit_length()
            ss = s + s
            mask = (1 << s) - 1
            it = map(int, toks); next(it); next(it)
            edges = [w << ss | u << s | v for u, v, w in zip(it, it, it)]
            edges.sort()
            for e in edges:
                u = e >> s & mask
                v = e & mask
                ru = parent[u]
                while parent[ru] != ru:
                    ru = parent[ru]
                parent[u] = ru
                rv = parent[v]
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
# bounded-weight bucket (sample-gated) with packed edges; unbounded: packed sort
# grind3: bucket span 10/100/1000 gated by sample, packed u<<s|v, cold bounded +13~24%
