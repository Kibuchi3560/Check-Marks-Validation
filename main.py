# marks = input(int(What is your marks?))
# def InputCheck():
#     try:
#         marks = float(input("What is your marks?"))
#     except ValueError:
#         print("Invalid input. Please enter a valid number.")
#         return None
    

# def ValidateInput(marks):
#     if marks is None:
#         return
    
#     if marks < 0:
#         print("Underscale")
#     elif marks >= 50 and (marks <= 100):
#         print("Pass")
#     elif marks > 100:
#         print(f"Marks should be less than 100, you entered {marks}")
#     else:
#         print("Fail")
    


# ValidateInput(InputCheck())
# def double_digit_separator(num):
    
#     num_str = str(num)
#     list_of_digits =list()  
#     list_of_digits.extend(num_str)
#     for x in list_of_digits:
#         if not x.isdigit():  # Append each digit
#             list_of_digits.remove(x)

#     return list_of_digits

# a1 = double_digit_separator(56798.9)
# print(a1)

def addTwoNumbers(l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        # result = []
        # for a, b in zip(l1, l2):
        #     r = 0
        #     two_digit_result = str(a+b+r)
        #     lst_two_digit_result = list(two_digit_result)
        #     if a + b <= 9:
        #         result.append(int(lst_two_digit_result[0]))
        #     else:
        #         result.append(int(lst_two_digit_result[1]))
        #         r += int(lst_two_digit_result[0])

        # return result

        if len(l1) > len(l2):
            l2.extend([0] * (len(l1) - len(l2)))
        elif len(l2) > len(l1):
            l1.extend([0] * (len(l2) - len(l1)))

        result = list(map(lambda x, y: x + y, l1, l2))
        final_result = []
        str_result = list(map(str, result))
        carry = 0
        count = 0
        while count < len(str_result):
            i = str_result[count]   
            if len(i) > 1:
                final_result.append(int(i[1]))
                carry += int(i[0])
            else:
                if int(str_result[count - 1]) >= 10 :
                    final_result.append(int(i) + carry)
                   
                else:
                    final_result.append(int(i))
            count += 1
        return final_result


a1 = addTwoNumbers([9,9,9,9], [1])
print(a1)
    

  


