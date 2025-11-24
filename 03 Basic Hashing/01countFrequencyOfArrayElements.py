def countFreq(arr):
    mp = {}
    ans = []
    for num in arr:
        mp[num] = mp.get(num,0) + 1

    for key, value in mp.items():
        ans.append([key,value])
    
    return ans

if __name__ == "__main__":
    arr = [10, 20, 10, 5, 20]

    ans = countFreq(arr)

    # sort the result in ascending order of the number
    ans.sort(key=lambda x: x[0])

    for x in ans:
        print(x[0], x[1])