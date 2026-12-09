
def sum_delitelei(n, d=1):
    # Шаг 1: Условие остановки (если d дошло до половины n или равно n)
    if d>(n/2):
        return 0
    if n%d==0:
      return d + sum_delitelei(n, d + 1)
    else:
        return sum_delitelei(n, d + 1)

def is_perfect(n):
     if sum_delitelei(n) == n:
        return True
     else:
         return False
print(is_perfect(6))   
print(is_perfect(12))  
