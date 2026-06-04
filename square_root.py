# review this code later...

left = 0
x = 10
right = x
answer = 0

while left <= right:
    middle = (left + right) // 2
    print(f"The middle: {middle}")
    square = middle * middle
    print(f"Square: {square}")

    if square == x:
        answer = middle
        break

    if square < x:
        answer = middle
        print(f"Answer: {answer}")
        left = middle + 1
        print(f"Left: {left}")

    else:
        right = middle - 1
        print(f"Right: {right}")

print(answer)