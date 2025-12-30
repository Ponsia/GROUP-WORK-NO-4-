try:
    file = open("john.txt", "r")
    content = file.read()
    print(content)

except FileNotFoundError:
    print("Error: File not found.")

except Exception as e:
    print("An error occurred:", e)

finally:
    if 'file' in locals() and not file.closed:
        file.close()
        print("File closed successfully.")