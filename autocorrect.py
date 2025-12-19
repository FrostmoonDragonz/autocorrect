def hammingDiff(word1, word2):
    count = 0

    for i in range(len(word1)):
        if word1[i] != word2[i]:
            count += 1

    return count
  

n = int(input())
for i in range(n):
    d, w = input().split(" ")
    d = int(d)
    w = int(w)
    correct = []

    for j in range(d):
        correct.append(input())

    misspell = []
    for j in range(w):
        misspell.append(input())

    for j in misspell: 
            diff = float("inf")
            auto = ""
            for k in range(len(correct)):
                if len(correct[k]) != len(j):
                    continue
                else:
                 dis = hammingDiff(correct[k], j)
                if diff > dis:
                    auto = correct[k]
                    diff = dis

            print(auto)

'''
1
3 5 
computer 
mouse 
program 
konpuder 
house 
compoooo 
anagram 
oeifeln

'''