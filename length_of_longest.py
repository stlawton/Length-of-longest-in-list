def length_of_longest(string_list: list):
  max_length = 0
  for item in string_list:
    if len(item) > max_length:
      max_length = len(item)
  return max_length

my_list = ["first", "second", "fourth", "eleventh"]
my_list2 = ["adele", "mark", "dorothy", "tim", "hedy", "richard"]
result = length_of_longest(my_list)
print(result)
result = length_of_longest(my_list2)
print(result)
