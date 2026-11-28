def dynamicArray(n, queries):
    seqList = [[] for _ in range(n)]
    lastAnswer = 0
    answer = []

    for query in queries:
        q, x, y = query
        idx = (x ^ lastAnswer) % n

        if q == 1:
            seqList[idx].append(y)

        elif q == 2:
            lastAnswer = seqList[idx][y % len(seqList[idx])]
            answer.append(lastAnswer)

    return answer
