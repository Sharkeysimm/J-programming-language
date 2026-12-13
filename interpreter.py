with open("main.j", "r") as file:
    code = file.read()

line = code.strip()
lines = code.splitlines()
next_word_is_rvalue = False

const dict{}

variables = {}
variable_name = []

for line in lines:
  words = line.split(" ")

  # Parse each word
  for word in words:
    if next_word_is_rvalue:
      variables[variable_name[-1]] = word

    if word.endswith(":"):
       next_word_is_rvalue = True
       variable_name.append(word.rstrip(":"))

