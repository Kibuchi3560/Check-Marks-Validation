# print("Hello World")

# age = 16

# if age >= 18:
#     print("You are an adult")
# else:
#     print("You are a minor")

# a = [2, 2, 31, 5, 5]
# def count_odd(list):
#     l = list[:]
#     c = 0
#     while c < len(l):
#         a = l[c]
#         if a % 2 == 0:
#             l.pop(c)
#             print(l)
#         else:
#             c += 1
#     return l

# result = count_odd(a)
# print("Odd numbers:", result)

# def even_numbers(l):
#     even = []
#     for n in l:
#         if n % 2 == 0:
#             even.append(n)
#             print(f"{n} is even")
#     return even

# result = even_numbers(a)
# print("Even numbers:", result)



     
# def reverse(x):
#     sign = -1
#     sign_str = str(sign)
#     x_string = str(x)
#     if str(x * sign).isdigit() : 
#         ## negative operaion
#         reverse = str(x * sign)[::-1]
#         if -2**31 <= int(reverse) <= 2**31 - 1 :
#             return (int(reverse) * sign)
#         else:
#             return 0
#     else:
#         ## positive operaion
#         product_string= str(x)
#         reverse = product_string[::-1]
#         if -2**31 <= int(reverse) <= 2**31 - 1 :
#             return int(reverse)
#         else:
#             return 0

# a = reverse(-8463847412)
# print(a)

def removeKdigits(num, k):
        """
        :type num: str
        :type k: int
        :rtype: str
        """

        if num.isdigit() and 1 <= k <= len(num) <= 10**5:
            # num is a string of digits, e.g. "2749", and k is an int
            max_num = []
            while len(max_num) < k :
               

            string_max_num = map(str, max_num)
            maximum = string_max_num.replace(" ", "")
            print(maximum)

            for a in max_num:
                output = num.remove(a)

            return output

print(removeKdigits("1432219", 3))