alphabet=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
def encryption(plain_text, shift_key):
    cipher_text=""
    for char in plain_text:
        position=alphabet.index(char)#x=position,n=shift_ley  
        new_position=(position+shift_key)%26#new_position=(x+n)%26
        cipher_text+=alphabet[new_position]
    print(f"Here is the text after encryption: {cipher_text}")

def decryption(cipher_text, shift_key):
    plain_text=""
    for char in cipher_text:
        position=alphabet.index(char)#x=position,n=shift_ley  
        new_position=(position-shift_key)%26#new_position=(x-n)%26
        plain_text+=alphabet[new_position]
    print(f"Here is the text after decryption: {plain_text}")

lets_end=False
while not lets_end:
    what_to_do=input("Type 'encrypt' for encryption,Type 'decrypt' for decryption\n")
    text=input("Type your message:\n")
    shift=int(input("Enter shift key:\n"))
    if what_to_do=="encrypt":
        encryption(plain_text=text,shift_key=shift)
    elif what_to_do=="decrypt":
        decryption(text, shift)
play_again=input("Type 'yes' to continue, Type 'no' to exit.\n")
if play_again=='no':
    lets_end=True
    print("Have a good day!! Bye..")
