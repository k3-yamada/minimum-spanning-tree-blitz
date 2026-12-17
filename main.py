def main():
    import os
    import gc
    gc.disable()

    name = os.listdir('/input')[0]
    data = open('/input/' + name, 'rb').read()

    try:
        from _json import make_scanner

        class Ctx:
            pass

        ctx = Ctx()
        ctx.object_hook = None
        ctx.object_pairs_hook = None
        ctx.parse_int = int
        ctx.parse_float = float
        ctx.parse_constant = float
        ctx.strict = True
        ctx.memo = {}
        scanner = make_scanner(ctx)
        text = '[' + data.decode().strip().translate(str.maketrans(' \n\r\t', ',,,,')) + ']'
        values = scanner(text, 0)[0]
    except Exception:
        values = list(map(int, data.split()))

    n = values[0]
    m = values[1]
    u = values[2::3]
    v = values[3::3]
    w = values[4::3]

    parent = [-1] * n
    total = 0
    need = n - 1

    if n <= 2000 and 4 * m >= n * (n - 1):
        # dense: heap early-stop instead of sorting all edges
        import heapq
        heap = list(zip(w, u, v))
        heapq.heapify(heap)
        while heap and need:
            ew, x, y = heapq.heappop(heap)
            while parent[x] >= 0:
                x = parent[x]
            while parent[y] >= 0:
                y = parent[y]
            if x == y:
                continue
            if parent[x] > parent[y]:
                x, y = y, x
            parent[x] += parent[y]
            parent[y] = x
            total += ew
            need -= 1
    else:
        # sparse Kruskal: sort edge indices by weight
        order = list(range(m))
        order.sort(key=w.__getitem__)
        for i in order:
            x = u[i]
            y = v[i]
            while parent[x] >= 0:
                x = parent[x]
            while parent[y] >= 0:
                y = parent[y]
            if x == y:
                continue
            if parent[x] > parent[y]:
                x, y = y, x
            parent[x] += parent[y]
            parent[y] = x
            total += w[i]
            need -= 1
            if need == 0:
                break

    ans = total if need == 0 else -1

    stem = name[:-3]
    open('/output/' + stem + '.out', 'w').write('%d\n' % ans)


main()
