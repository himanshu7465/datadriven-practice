def roman_to_int(s: str) -> int:
  dic = {'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
  res = 0
  i = len(s)-1
  
  while i >= 0:
    dig = s[i]
    val = dic[dig]
    
    if i != 0:
      prev_dig = s[i-1]
      if dic[prev_dig] < dic[dig]: 
        val = dic[dig]-dic[prev_dig]
        i -= 1
        
    res += val
    i -= 1
     
  return res
