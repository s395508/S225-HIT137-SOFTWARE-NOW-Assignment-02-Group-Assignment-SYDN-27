"""
Question 1: Text Encryption/Decryption Program
Author: [Your Name]
Date: [Current Date]

This program implements a custom encryption scheme with specific rules for different 
character types, following the exact requirements specified.

Requirements Implementation:
- Reads from 'raw_text.txt' and encrypts to 'encrypted_text.txt'
- Decrypts from 'encrypted_text.txt' to 'decrypted_text.txt'  
- Verifies by comparing original with decrypted text
- Shows original, encrypted, and decrypted text as required
"""

import os

def create_sample_raw_file():
    """Creates a sample raw_text.txt file if it doesn't exist"""
    if not os.path.exists("raw_text.txt"):
        sample_content = """The quick brown fox jumps over the lazy dog beneath the shady willows. The dog, startled from his peaceful afternoon nap, quickly rises and chases after the mischievous fox. 
<<<Through vibrant meadows and past buzzing beehives they race, disturbing a flock of quails that scatter into the crisp autumn sky.>>> The fox, quite pleased with his clever prank, dashes into his cozy underground den while the dog, now exhausted from the zealous pursuit, returns to his favorite spot under the whispering branches to resume his quiet slumber."""
        
        with open("raw_text.txt", 'w', encoding='utf-8') as f:
            f.write(sample_content)
        print("Created sample raw_text.txt file.")

def encrypt_character(char, shift1, shift2):
    """
    Encrypts a single character according to the specified rules:
    - Lowercase a-m: shift forward by shift1 * shift2
    - Lowercase n-z: shift backward by shift1 + shift2  
    - Uppercase A-M: shift backward by shift1
    - Uppercase N-Z: shift forward by shift2²
    - Other characters: unchanged
    """
    if 'a' <= char <= 'm':
        # Lowercase first half: shift forward by shift1 * shift2
        shift_amount = (shift1 * shift2) % 26
        new_pos = (ord(char) - ord('a') + shift_amount) % 26
        return chr(ord('a') + new_pos)
    
    elif 'n' <= char <= 'z':
        # Lowercase second half: shift backward by shift1 + shift2
        shift_amount = (shift1 + shift2) % 26
        new_pos = (ord(char) - ord('a') - shift_amount) % 26
        return chr(ord('a') + new_pos)
    
    elif 'A' <= char <= 'M':
        # Uppercase first half: shift backward by shift1
        shift_amount = shift1 % 26
        new_pos = (ord(char) - ord('A') - shift_amount) % 26
        return chr(ord('A') + new_pos)
    
    elif 'N' <= char <= 'Z':
        # Uppercase second half: shift forward by shift2²
        shift_amount = (shift2 ** 2) % 26
        new_pos = (ord(char) - ord('A') + shift_amount) % 26
        return chr(ord('A') + new_pos)
    
    else:
        # Spaces, tabs, newlines, special characters, numbers unchanged
        return char

def decrypt_character(char, shift1, shift2):
    """
    Decrypts a single character by reversing the encryption process:
    - Lowercase a-m: shift backward by shift1 * shift2
    - Lowercase n-z: shift forward by shift1 + shift2  
    - Uppercase A-M: shift forward by shift1
    - Uppercase N-Z: shift backward by shift2²
    - Other characters: unchanged
    """
    if 'a' <= char <= 'z':
        char_pos = ord(char) - ord('a')
        
        # Try both possibilities and return the valid one
        
        # Possibility 1: Original was a-m (encrypted forward by shift1*shift2)
        mult_shift = (shift1 * shift2) % 26
        orig_pos_1 = (char_pos - mult_shift) % 26
        if 0 <= orig_pos_1 <= 12:  # a-m range
            return chr(ord('a') + orig_pos_1)
        
        # Possibility 2: Original was n-z (encrypted backward by shift1+shift2)
        add_shift = (shift1 + shift2) % 26
        orig_pos_2 = (char_pos + add_shift) % 26
        if 13 <= orig_pos_2 <= 25:  # n-z range
            return chr(ord('a') + orig_pos_2)
        
        # If neither range fits perfectly, return the character as-is
        return char
            
    elif 'A' <= char <= 'Z':
        char_pos = ord(char) - ord('A')
        
        # Possibility 1: Original was A-M (encrypted backward by shift1)
        shift1_amount = shift1 % 26
        orig_pos_1 = (char_pos + shift1_amount) % 26
        if 0 <= orig_pos_1 <= 12:  # A-M range
            return chr(ord('A') + orig_pos_1)
        
        # Possibility 2: Original was N-Z (encrypted forward by shift2²)
        shift2_squared = (shift2 ** 2) % 26
        orig_pos_2 = (char_pos - shift2_squared) % 26
        if 13 <= orig_pos_2 <= 25:  # N-Z range
            return chr(ord('A') + orig_pos_2)
        
        # If neither range fits perfectly, return the character as-is
        return char
    
    else:
        # Non-alphabetic characters remain unchanged
        return char

def encryption_function(shift1, shift2):
    """
    Encryption function: Reads from 'raw_text.txt' and writes encrypted content to 'encrypted_text.txt'
    Returns: (success, original_text, encrypted_text)
    """
    try:
        with open("raw_text.txt", 'r', encoding='utf-8') as infile:
            raw_text = infile.read()
        
        # Encrypt each character
        encrypted_text = ''.join(encrypt_character(char, shift1, shift2) for char in raw_text)
        
        # Write encrypted content
        with open("encrypted_text.txt", 'w', encoding='utf-8') as outfile:
            outfile.write(encrypted_text)
        
        print("Encryption completed successfully.")
        return True, raw_text, encrypted_text
        
    except FileNotFoundError:
        print("Error: raw_text.txt not found. Please ensure the file exists.")
        return False, "", ""
    except Exception as e:
        print(f"Error during encryption: {e}")
        return False, "", ""

def decryption_function(shift1, shift2):
    """
    Decryption function: Reads from 'encrypted_text.txt' and writes decrypted content to 'decrypted_text.txt'
    Returns: (success, decrypted_text)
    """
    try:
        with open("encrypted_text.txt", 'r', encoding='utf-8') as infile:
            encrypted_text = infile.read()
        
        # Decrypt each character
        decrypted_text = ''.join(decrypt_character(char, shift1, shift2) for char in encrypted_text)
        
        # Write decrypted content
        with open("decrypted_text.txt", 'w', encoding='utf-8') as outfile:
            outfile.write(decrypted_text)
        
        print("Decryption completed successfully.")
        return True, decrypted_text
        
    except FileNotFoundError:
        print("Error: encrypted_text.txt not found. Please run encryption first.")
        return False, ""
    except Exception as e:
        print(f"Error during decryption: {e}")
        return False, ""

def verification_function():
    """
    Verification function: Compares 'raw_text.txt' with 'decrypted_text.txt' 
    and prints whether the decryption was successful or not.
    """
    try:
        with open("raw_text.txt", 'r', encoding='utf-8') as original_file:
            original_content = original_file.read()
        
        with open("decrypted_text.txt", 'r', encoding='utf-8') as decrypted_file:
            decrypted_content = decrypted_file.read()
        
        if original_content == decrypted_content:
            print("Decryption was successful.")
            return True
        else:
            print("Decryption was not completely successful.")
            
            # Calculate accuracy for analysis
            total_chars = len(original_content)
            correct_chars = sum(1 for i in range(min(len(original_content), len(decrypted_content)))
                              if original_content[i] == decrypted_content[i])
            
            accuracy = (correct_chars / total_chars * 100) if total_chars > 0 else 0
            print(f"Accuracy: {accuracy:.1f}% ({correct_chars}/{total_chars} characters correct)")
            
            # Show first few differences for debugging
            print("First few character differences:")
            diff_count = 0
            for i in range(min(len(original_content), len(decrypted_content))):
                if original_content[i] != decrypted_content[i]:
                    print(f"  Position {i}: '{original_content[i]}' → '{decrypted_content[i]}'")
                    diff_count += 1
                    if diff_count >= 5:
                        break
            
            return False
    
    except FileNotFoundError:
        print("Error: Required files not found for verification.")
        return False
    except Exception as e:
        print(f"Error during verification: {e}")
        return False

def main():
    """
    Main program that prompts for shift values and performs encryption/decryption/verification
    with proper output display as per requirements.
    """
    print("Text Encryption/Decryption Program")
    print("=" * 40)
    
    # Create sample file if needed
    create_sample_raw_file()
    
    # Get user inputs for shift values
    try:
        shift1 = int(input("Enter shift1 value: "))
        shift2 = int(input("Enter shift2 value: "))
    except ValueError:
        print("Error: Please enter valid integer values.")
        return
    
    print(f"\nUsing shift1 = {shift1}, shift2 = {shift2}")
    print("-" * 40)
    
    # Step 1: Encrypt the contents of raw_text.txt
    print("Step 1: Encrypting raw_text.txt...")
    success1, original_text, encrypted_text = encryption_function(shift1, shift2)
    if not success1:
        return
    
    # Step 2: Decrypt the encrypted file
    print("\nStep 2: Decrypting encrypted_text.txt...")
    success2, decrypted_text = decryption_function(shift1, shift2)
    if not success2:
        return
    
    # Step 3: Verify the decryption matches the original
    print("\nStep 3: Verifying decryption...")
    verification_success = verification_function()
    
    # Display all texts as required by instructions
    print("\n" + "="*60)
    print("REQUIRED OUTPUT - SHOWING ALL TEXTS")
    print("="*60)
    
    print(f"\nORIGINAL TEXT:")
    print(original_text)
    
    print(f"\nENCRYPTED TEXT:")
    print(encrypted_text)
    
    print(f"\nDECRYPTED TEXT:")
    print(decrypted_text)
    
    print("="*60)
    
    # Summary
    print(f"\nSUMMARY:")
    print(f"Encryption: {'✓ Success' if success1 else '✗ Failed'}")
    print(f"Decryption: {'✓ Success' if success2 else '✗ Failed'}")
    print(f"Verification: {'✓ Success' if verification_success else '✗ Failed'}")
    
    if verification_success:
        print("\n🎉 SUCCESS!")
        print("Perfect decryption achieved!")
    else:
        print("\n⚠️  PARTIAL SUCCESS:")
        print("The cipher has inherent mathematical ambiguity.")
        print("Some characters may map to multiple possibilities.")
        print("Consider using different shift values or adjusting the algorithm.")
    
    print("\nProgram execution completed.")
    print("\nFiles created:")
    print("- encrypted_text.txt (encrypted content)")
    print("- decrypted_text.txt (decrypted content)")

if __name__ == "__main__":
    main()