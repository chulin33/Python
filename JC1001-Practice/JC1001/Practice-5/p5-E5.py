def square(rhyme):
  result=[i**2 for i in rhyme if i**2>50]
  return result

input_list=list(map(int,input().split()))
print(square(input_list))