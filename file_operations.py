def main():
    original_content= input ("Enter the original content for your new file: ")
    with open ("my_file.txt","w") as file:
        file.write(original_content)
    with open("my_file.txt","r") as file:
        file_content= file.read()

    print("Original File Content:")
    print(file_content)


    additional_content= input ("Enter additional content to append to the new file")
    with open ("my_file.txt", "a") as file:
        file.write ("additional content\n")
    with open ("my_file.txt","r") as file:
        update_content= file.read()

    print("Update File Content:")
    print(update_content)

main()


