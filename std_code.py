import os
user_quote = input("Enter your Fav code: ")
user_file = input("Enter your File name: ")

root, extension = os.path.splitext(user_file)


if extension == ".txt":
  with open(user_file, "a") as f:
    f.write(user_quote)
else:
  print("file must have .txt extension ")

