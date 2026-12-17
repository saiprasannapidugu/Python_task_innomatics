#LCM of two numbers
# def LCM(a,b):
#     n=max(a,b)
#     while(n<=a*b):
#         if(n%a==0 and n%b==0):
#             return n
#         n=n+1
# def GCD(a,b):
#     n=min(a,b)
#     while(n>=1):
#         if(a%n==0 and b%n==0):
#             return n
#         n=n-1
# def dec_to_bin(n):
#     s=''
#     while(n>0):
#         r=n%2
#         s=str(r)+s
#         n=n//2
#     return s

# def bin_to_dec(s):
#     decimal=0
#     i=0
#     while(i<len(s)):
#         if(s[i]=='1'):
#             decimal+=2**(len(s)-i-1)
#         i=i+1
#     return decimal
# # a=int(input('Enter the value of a:'))
# # b=int(input('Enter the value of b:'))
# # # print(LCM(a,b))
# # print(GCD(a,b))

# s=input('Enter value of s:')
# print(bin_to_dec(s))

#pascals pattern
# def pattern(n):
#     arr=[1]
#     print(" "*(n-1),*arr)
#     i=2
#     while(i<=n):
#         row=[1]
#         j=1
#         while(j<len(arr)):
#             row.append(arr[j]+arr[j-1])
#             j+=1
#         row.append(1)
#         arr=row
#         print(" "*(n-i),*row)
#         i+=1
# pattern(6)

#second largest element in array
# def secondlar(arr):
#     lar=arr[0]
#     slar=arr[0]
#     for i in range(0,len(arr),1):
#         if(arr[i]>lar):
#             slar=lar
#             lar=arr[i]
#         elif(arr[i]>slar and lar!=arr[i]):
#             slar=arr[i]
#     print(slar)
# secondlar([20,10,3,4,22,70,33,52])

#remove duplicates
# def remove_dup(arr):
#     res=[]
#     freq={}
#     i=0
#     while(i<len(arr)):
#         if(arr[i] in freq):
#             freq[arr[i]]+=1
#         else:
#             freq[arr[i]]=1
#             res.append(arr[i])
#         i=i+1
#     print(res)
# remove_dup([3,4,5,6,3,9,4])

#rotate arr with k positions
# def rotate(arr,k):
#     n=len(arr)
#     i=0
#     while(i<k%n):
#         last=arr[n-1]
#         j=n-1
#         while(j>0):
#             arr[j]=arr[j-1]
#             j=j-1
#         arr[0]=last
#         i=i+1
#     print(arr)     
# rotate([1,2,3,4,5],2)


#palindrom string or not using two pointer
# def palindrom(s):
#     l=len(s)
#     i=0
#     j=l-1
#     while(i<=j):
#         if(s[i]==s[j]):
#             i+=1
#             j-=1
#         else:
#             return False
#     return True
# print(palindrom("abcba"))

#printing substrings
# def substrings(s):
#     n=len(s)
#     for i in range(n):
#         ss=""
#         for j in range(i,n):
#             ss+=s[j]
#             print(ss)
# print(substrings("lion"))


#3.find the largest substring without using duplicate
# def largest_substring(s):
#     n=len(s)
#     max_sub=""
#     for i in range(n):
#         ss=""
#         for j in range(i,n):
#             if s[j] not in ss:
#                 ss+=s[j]
#         if len(ss)>len(max_sub):
#             max_sub=ss
#     return max_sub
# print(largest_substring("abcabcbb"))

#print palindrome substrings
# def palindrom_sub(s):
#     n=len(s)
#     largest=""
#     for i in range(n):
#         ss=""
#         for j in range(i,n):
#             ss+=s[j]
#             if ss==ss[::-1] and len(ss)> len(largest):
#                 largest=ss
#     return largest
# print(palindrom_sub('madamscadacs'))

#moving zeros to end (first approch)
# def move_zeros_end_nspace(arr):
#     n=len(arr)
#     newarr=[]
#     i=0
#     while(i<n):
#         if(arr[i]!=0):
#             newarr.append(arr[i])    
#         i=i+1
#     l=len(arr)-len(newarr)
#     for j in range(0,l,1):
#         newarr.append(0)
#     return newarr
# print(move_zeros_end_nspace([3,0,1,0,2,7,0,9]))

#moving zeros (n square complexity)
# def move_zeros_end_nsqr(arr):
#     n=len(arr)
#     i=0
#     while(i<n):
#         if(arr[i]==0):
#             last=arr[i]
#             j=i
#             while(j<n-1):
#                 arr[j]=arr[j+1]
#                 j=j+1
#             arr[n-1]=last
#         else:
#             i=i+1
#     return arr
# print(move_zeros_end_nsqr([3,0,1,0,2,7,0,9]))


#moving zeros(two pointer)
def move_zero_end_tp(arr):
    n=len(arr)
    i=0
    while(i<n and arr[i]!=0):
        i=i+1
    j=i+1
    while(j<n):
        if(arr[j]!=0):
            temp=arr[i]
            arr[i]=arr[j]
            arr[j]=temp
            i+=1
        while(i<n and arr[i]!=0):
            i=i+1
        j+=1
    return arr
print(move_zero_end_tp([3,0,1,0,2,7,0,9]))

    

        





