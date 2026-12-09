def convert_to_base(number,base):
    symbols="0123456789ABCDEF"
    if number<base:
        return symbols[number]   
    return convert_to_base(number//base,base) + symbols[number%base]  

number=20
base= 3
print (convert_to_base(number,base))
