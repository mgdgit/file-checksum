from .checksum import checksum

def main():
    user_file = input("Write the file's name with its extension: ")
    checksum(user_file)

if __name__ == "__main__":
    main()