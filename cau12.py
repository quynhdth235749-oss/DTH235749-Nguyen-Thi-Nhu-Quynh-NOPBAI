def oscillate(start, end):
    i = abs(start)
    while i >= 1:
        yield -i
        yield i
        i -= 1

    yield 0
    yield 0
    for j in range(1, end):
        yield j
        yield -j

print("Kết quả mong muốn: -3 3 -2 2 -1 1 0 0 1 -1 2 -2 3 -3 4 -4")
print("Kết quả chạy code: ", end='')
for n in oscillate(-3, 5):
    print(n, end=' ')