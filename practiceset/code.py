# from collections import Counter

# str = "programming"

# freq = Counter(str)

# print(freq)


# str = "programming"

# freq = {}

# for c in str:
#     if c in freq:
#         freq[c]+=1
#     else:
#         freq[c] = 1

# print(dict(freq))



# No Built-in Max:* Find the maximum number in a list without using the max() function.

# list = [10,20,30,40]
# max =0

# for i in (list):
#     if i>max:
#         max = i

# print(max)

# second largest 
  
# second largest


# list = [10,60,80,50]
# first = 0
# second =0
# for i in(list):
#     if i > first:
#         second = first
#         first = i
#     elif(i<first and second !=first):
#         second = max(i,second)



# print(second)
# print(first)\

# *SQL to Pandas:* How do you perform a "Left Join" in Pandas? (Answer: pd.merge(df1, df2, on='ID', how='left')).

#  7. *String Reversal:* Reverse a string without using the [::-1] shortcut (use a loop).

# str = "sakshi"

# print(str[::-1])

# *List Comprehension:* How do you create a list of squares of even numbers from 1 to 20 in a single line?

# squares = [x*x for x in range(1,21) if x%2 ==0]
# print(squares)



# for x in range (1,21):
#     if(x%2==0):
#         print(x*2)

# removing duplicate while keeping the order same 

# nums = [1,2,2,3,3,4,5]
# result = []

# for i in (nums):
#     if i not in result:
#         result.append(i)


# print(result)

# method 2 from dict keyword

# nums = [1,2,2,3,3,4,5]
# result = list(dict.fromkeys(nums))

# print(result)

# def square(x):
#     return x*x

# print(square(5))

# square = lambda x: x*x
# print(square(5))

# keys = ["name","age","course"]
# value = ["sakshi",22,"cse"]
# result = dict(zip(keys,value))
# print(result)

## concating two list 
# l1 = [1,2,3,4]
# l2 =[5,6,7]
# l2.extend(l1)
# print(l2)

#string tuple immutable

## palindrome

# str = "madam"
# str1 = str[::-1]
# if(str==str1):
#     print("pallindrome")
# else:
#     print("not pallindrome")


#without enumerate 

# fruits = ["apple","banna","orange","gauva"]
# index =0

# for fruit in fruits :
#     print(index,fruit)
#     index = index+1

## with enumerator

# fruits = ["apple","banna","orange","gauva"]

# for index, fruit in enumerate(fruits):
#     print(index,fruit)

## memory management follow 

# Object Created
#      Reference Count Increases
#       ↓
# Reference Removed
#       ↓
# Reference Count = 0
#       ↓
# Memory Freed

# Circular Reference?
#       ↓
# Garbage Collector Cleans It ↓








# | Feature               | Shallow Copy | Deep Copy |
# | --------------------- | ------------ | --------- |
# | Copies outer object   | Yes          | Yes       |
# | Copies nested objects | No           | Yes       |
# | Shared references     | Yes          | No        |
# | Faster                | Yes          | Slower    |
# | Memory usage          | Less         | More      |

   
# l1 = [1,2,3,4]
# l2 = [7,6,3,4]
# result = []
# for i in(l1):
#     for j in(l2):
#         if i ==j:
#             result.append(i)

       
# print(result)

#list intersection method 

# l1 =  [1,2,3,4]
# l2 = [7,6,3,4]

# result = list(set(l1)&set(l2))
# print(result)


# | Feature               | `map()`       | `apply()`              |
# | --------------------- | ------------- | ---------------------- |
# | Works on              | Series only   | Series + DataFrame     |
# | Element-wise          | Yes           | Yes                    |
# | Row/Column operations | No            | Yes                    |
# | More flexible         | No            | Yes                    |
# | Common use            | value mapping | custom transformations |

## use of map

##import pandas as pd

# what if when the data has largeset more than ram

# for chunk in pd.read_csv("large_file.csv", chunksize=10000):
#     print(chunk.head())


# text = "i love machine learning"

# token = text.split()
# print(token)
# print(len(token))

# list = ["sakshi","abhinav" ,300,"na"]

# for i in list:

#     if isinstance(i,int):     ##isinstace is function which check is the list is list or strig
#         print("integer occur",i)
#         break
#     else :
#         print(i)

# def calculate (x):
#     square = x*x
#     cube = x*x*x
#     return cube

# print(calculate(4))

##character frequency most frequent character

# text = "programmmmiiiiiing"

# freq = {}
 
# for char in text:
#     if char in freq:
#         freq[char]+=1
#     else:
#         freq[char] = 1

# store = freq.values()
# max =0

# for i in store:
#     if(i>max):
#         max = i


# print(max)



# def fibonnaci (n):
#     a,b = 0,1
#     for i in range (n):
#         print(a)
#         a=b
#         b=a+b
    


# print(fibonnaci(10))


# def fibonnaci_recur(n):
#     if n <=1:
#         return n
#     else:
#         return fibonnaci_recur(n-1)+fibonnaci_recur(n-2)
    
# n =10

# for i in range(n):
#     print(fibonnaci_recur(i),end=" ")



