

nums=[1,2,2,3,4,4,4]
# for num in nums:
#     print(num,nums.count(num))

freq={}

for num in nums:
    if num in freq:
        freq[num] +=1
    else:
        freq[num]=1
        
print(freq)       