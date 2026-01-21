def power(x,n):
  if n ==0:
    return 1
  half = power(x,n//2)
  result= half*half
  if n%2==1:
    result = (result*x)
  return result
print(power(2,7))