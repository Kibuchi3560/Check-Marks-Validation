def check_datatypes(data):
    even = []
    odd = []
    floats = []
    booleans = []
    strings = []

    for i in data:
        if isinstance(i, bool):
            booleans.append(i)  
        elif isinstance(i, float):
            floats.append(i)
        elif isinstance(i, int):
            if i % 2 == 0:
                even.append(i)
            else:
                odd.append(i)
        elif isinstance(i, str):
            strings.append(i)
        else:
            raise ValueError("Invalid data type found in the list.")

    return even, odd, floats, booleans, strings       

def checkfile(filename):
    try:
        with open(filename, 'r') as file:
            content_list = file.readlines()
            list_of_alnums = []
            list_of_digits = []
            list_of_strings = []
            for content in content_list:
                clean_content = content.strip()
                if clean_content:
                    clean_content = clean_content.split(",")
                    list_of_alnums.extend([x.strip() for x in clean_content if x.strip().isalnum()])
                    list_of_digits.extend([x.strip() for x in clean_content if x.strip().isdigit()])
                    list_of_strings.extend([x.strip() for x in clean_content if x.strip().isalpha()])
                else:
                    raise ValueError("Empty line found in the file.")

            return list_of_alnums, list_of_digits, list_of_strings

    except FileNotFoundError:
        return f"File '{filename}' not found."  

