def no_duplicate(rhyme):
  result=[]
  for i in rhyme:
    if i not in result:
      result.append(i)
  return result

input_list=list(input())
print(no_duplicate(input_list))