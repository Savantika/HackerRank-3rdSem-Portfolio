def matchingStrings(stringList, queries):
    frequency = {}

    for string in stringList:
        frequency[string] = frequency.get(string, 0) + 1

    result = []

    for query in queries:
        result.append(frequency.get(query, 0))

    return result
