def first_repeat_letter(x):
    actual_str_len= len(x)

    for i in x:
        z=len(x.replace(i,""))
        if z==actual_str_len-1:
            return i
        
    return "no repetative char"