#Collect user favorite quote as input
quote = input('Kindly enter your favourite quote. \n>>> ')

#Collect user's preferred file name
file_name = input('Kindly enter your preferred file name. \n>>> ')

#Store user's favourite quote in a file
with open(file_name + ".txt", "a") as f:
    f.write(quote)