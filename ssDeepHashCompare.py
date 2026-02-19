import os
import re
import base64
import binascii
import subprocess
import matplotlib.pyplot as plt

def calculate_ssdeep_hash(file_path):
    result = subprocess.run(["ssdeep", "-c", file_path], shell=True, capture_output=True, text=True, cwd="C:\\Users\\robbi")
    if result.returncode == 0:
        return result.stdout.strip()
    else:
        raise RuntimeError("Error calculating ssdeep hash")

def wav_to_base64(file_path):
    with open(file_path, 'rb') as f:
        file_data = f.read()
    base64_data = base64.b64encode(file_data).decode('utf-8')
    return base64_data

def main(directory_path):
    base64_hashes = []
    files = os.listdir(directory_path)
    for file in files:
        file_path = os.path.join(directory_path, file)
        if os.path.isfile(file_path):
            print("Processing file:", file_path)
            base64_hash = wav_to_base64(file_path)
            base64_hashes.append(base64_hash)
    #print(base64_hashes)
    return base64_hashes

'''
# ASCII VERSION

def plot_hashes(hashes):
    for i, hash_value in enumerate(hashes):
        ascii_values = [ord(char) for char in hash_value]
        plt.plot(ascii_values, label=f'File {i+1}')

    plt.xlabel('Character Index')
    plt.ylabel('ASCII Value')
    plt.title('ASCII Representation of ssdeep Hashes')
    plt.legend()
    plt.show()
'''

# BASE 64 VERSION

def plot_hashes(hashes):
    for i, hash_value in enumerate(hashes):
        try:
            padded_hash_value = hash_value + '=' * (4 - len(hash_value) % 4)
            hash_value_cleaned = re.sub(r'[^A-Za-z0-9+/=]', ' ', padded_hash_value)
            binary_data = base64.b64decode(hash_value_cleaned).hex()
            binary_values = [int(byte, 16) for byte in binary_data]
            plt.plot(binary_values, label=f'File {i+1}')
        except binascii.Error:
            print(f"Invalid base64 string at index {i}: {hash_value}")
            plt.plot([], label=f'File {i+1} (Invalid)', color='red')  

    plt.xlabel('Byte Index')
    plt.ylabel('Binary Value')
    plt.title('Binary Representation of Base64 Encoded File Contents')
    plt.legend()
    plt.show()



def clean_ssdeep_hash(ssdeep_hash):
    hash_value_cleaned = re.sub(r'[^A-Za-z0-9+/=]', ' ', ssdeep_hash)
    padded_hash_value = hash_value_cleaned + '=' * (4 - len(hash_value_cleaned) % 4)
    final_hash_value = re.sub(r'={3,}$', '=', padded_hash_value)
    return final_hash_value





if __name__ == "__main__":
    directory_path = str(input("Input directory containing files - will compare the hashes of both files via ssDeep: "))
    hashes=[]
    for file_name in os.listdir(directory_path):
        if file_name.endswith(".wav"):
            file_path = os.path.join(directory_path, file_name)
            result=calculate_ssdeep_hash(file_path)
            result=result.split(",")[2].split(':')[1]
            cleaned_hash = clean_ssdeep_hash(result)
            hashes.append(cleaned_hash)
    
    print(hashes)
    print(cleaned_hash)
    plot_hashes(hashes)



# 