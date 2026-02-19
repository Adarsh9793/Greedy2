def mysort(e):
    return e[1]

def solve(meetings):
    meetings.sort(key = mysort)
    count = 0
    curr = -1

    for i,j in meetings:
        print(i,j)
        if curr == -1:
            count+=1
            curr = j
            continue

        if i > curr:
            count+=1
            curr = j

    return count

meetings = [[3,4] , [1,4] , [1,2]]
print(solve(meetings))