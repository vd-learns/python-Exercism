def leap_year(year):
    a = year%100
    b = year%400
    c = year%4

    if not bool(c):
        if not bool(a):
            if not bool(b):
                return True
            else:
                return False

        else:
            return True


    else:
        return False
            
    
