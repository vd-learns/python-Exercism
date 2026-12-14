def convert(number):
    result =""
    if number % 3 == 0:
        result+="Pling"
        #return result
    if number % 5 == 0:
        result+="Plang"
        #return result
    if number % 7 == 0:
        result+="Plong"
        #return result 
    
    if  result =="":
        return str(number)
    else:
        return result


""" alternate solution"""
def convert(number):
    result = ""

    for factor, sound in [(3, "Pling"), (5, "Plang"), (7, "Plong")]:
        if number % factor == 0:
            result += sound

    return result if result else str(number)
