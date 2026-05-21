def fibonaci_series(n):
    series = [0,1]
    for _ in range(n-1):
        print(series)
        print(series[-1])
        print(series[-2])
        print("=====================================")
        series.append(series[-1]+series[-2])
    print(series)
    print("========================================================")
    return series[-1]

n = 10
nth_fib = fibonaci_series(n)
print(f"Nth fibonaci series value: {nth_fib}")