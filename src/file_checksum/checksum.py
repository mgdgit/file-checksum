import hashlib

def checksum(user_file: str):
    user_file = user_file.strip()

    if "/" in user_file or "\\" in user_file:
        print("The file has to be in the same directory as the script.")
    else:
        apply_hash = hashlib.sha256()
        chunk_size = 8192

        try:
            with open(user_file, "rb") as file:
                while True:
                    chunk = file.read(chunk_size)
                    if not chunk:
                        break
                    apply_hash.update(chunk)

            data_hashed = apply_hash.hexdigest()

            try:
                with open(f"{user_file}_current_hash.txt", "r") as hash_file:
                    current_hash = hash_file.read().strip()

                if data_hashed != current_hash:
                    print(f"\nThe file has been modified! Saving new hash on {user_file}_current_hash.txt...")

                    with open(f"{user_file}_current_hash.txt", "w") as hash_file:
                        hash_file.write(data_hashed)
                else:
                    print("\nThe file is still the same.")
            except FileNotFoundError:
                with open(f"{user_file}_current_hash.txt", "w") as hash_file:
                        hash_file.write(data_hashed)
                
                print(f"\n{user_file}_current_hash.txt created.")
    
        except FileNotFoundError:
            print("\nThat file doesn't exist.") 