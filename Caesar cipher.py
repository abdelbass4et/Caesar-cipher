import string


print("*" * 70)
print('''
                               _______  _         _______  _______  _______  _______    
|\     /|(  ____ \( \      (  ____ \(   ___  )(       )(  ____ \   
| )   ( || (    \/| (      | (    \/| (   ) || () () || (    \/  
| | _ | || (__    | |      | |      | |   | || || || || (__      
| |( )| ||  __)   | |      | |      | |   | || |(_)| ||  __)      
| || || || (      | |      | |      | |   | || |   | || (         
| () () || (____/\| (____/\| (____/\| (___) || )   ( || (____/\   
(_______)(_______/(_______/(_______/(_______)|/     \|(_______/                                                                                                                                  
''')
print("*" * 70)
print("  🌟 Caesar-Cipher-Tool: Sicher & Schnell 🌟")
print("*" * 70)

# 📋 قائمة الخيارات
print("\n📝 BITTE WÄHLEN SIE EINE OPTION:")
print("  1️⃣ -> Verschlüsselung ")
print("   2️⃣ -> Entschlüsselung ")
user_chose = int(input('\n👉 Ihre Wahl (1 oder 2): '))

def Decryption(message, shift):
    Alphabet_capital = string.ascii_uppercase
    Alphabet_letters = string.ascii_lowercase
    decrypted_word = ''
    for char in message:
        if char in Alphabet_letters:
            old_position = Alphabet_letters.index(char)
            steps = shift
            while steps > 0:
                new_position = old_position - 1
                if new_position < 0:
                    new_position = 25
                old_position = new_position
                steps -= 1
            decrypted_word += Alphabet_letters[new_position]
        elif char in Alphabet_capital:
            old_position = Alphabet_capital.index(char)
            steps = shift
            while steps > 0:
                new_position = old_position - 1
                if new_position < 0:
                    new_position = 25
                old_position = new_position
                steps -= 1
            decrypted_word += Alphabet_capital[new_position]
        else:
            decrypted_word += char
    
    
    print("\n" + "="*50)
    print(f"🔓 ERGEBNIS: {decrypted_word}")
    print("="*50)

def encryption(message, shift):
    Alphabet_capital = string.ascii_uppercase
    Alphabet_letters = string.ascii_lowercase
    encrypted_word = ''
    for char in message:
        if char in Alphabet_letters:
            old_position = Alphabet_letters.index(char)
            steps = shift
            while steps > 0:
                new_position = old_position + 1
                if new_position > 25:
                    new_position = 0
                old_position = new_position
                steps -= 1
            encrypted_word += Alphabet_letters[new_position]
        elif char in Alphabet_capital:
            old_position = Alphabet_capital.index(char)
            steps = shift
            while steps > 0:
                new_position = old_position + 1
                if new_position > 25:
                    new_position = 0
                    old_position = new_position 
                steps -= 1
            encrypted_word += Alphabet_capital[new_position]
        else:
            encrypted_word += char
            
    
    print("\n" + "="*50)
    print(f"🔐 ERGEBNIS:     {encrypted_word}      ")
    print("="*50)


print("\n--- 📝 EINGABE ---")
word = input('🔤 Satz eingeben: ')
steps_input = int(input('🔢 Verschiebung (Schritte): '))


if user_chose == 1:
    encryption(message=word, shift=steps_input)
elif user_chose == 2:
    Decryption(message=word, shift=steps_input)
else:
    print('\n❌ FEHLER: Bitte nur 1 oder 2 wählen!')

print("\n✨ Vielen Dank für die Nutzung! ✨")




 


 