import hashlib

def hash_func(phrase, num_zeros):
    i = 48079
    while True:
        data = phrase + str(i)
        hash_result = hashlib.sha256(data.encode()).hexdigest()
        if hash_result.startswith('0' * num_zeros):
            return i, hash_result
        i += 1

if __name__ == "__main__":
    phrase = "Hello, world!"
    num_zeros = 4
    number, hash_value = hash_func(phrase, num_zeros)
    print(f"附加的数字: {number}")
    print(f"生成的哈希值: {hash_value}")
