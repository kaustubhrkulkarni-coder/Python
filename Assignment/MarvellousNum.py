def ChkPrime(newData):
    primeList = []
    for i in range(len(newData)):
        isPrime = True
        if newData[i]<=1:
            isPrime = False
            continue
        for j in range(2,newData[i]):
            if newData[i] % j == 0:
                isPrime = False
                break
        if isPrime:
            primeList.append(newData[i])
    print(primeList)
    sum = 0
    for k in range(len(primeList)):
        sum = sum + primeList[k]
    return sum
