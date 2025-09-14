import random,string

def generate_password():
    print("Hey! Let's build you a password.")
    while True:
        try:
            length=int(input("How long should it be? "))
            if length<4:
                print("Too short! Pick at least 4.")
                continue
            break
        except ValueError:
            print("Hmm, that’s not a number. Try again.")
    
    print("\nChoose style:")
    print("1. Letters only")
    print("2. Letters + Numbers")
    print("3. Strong (Letters + Numbers + Symbols)")
    choice=input("Your pick (1/2/3): ")
    
    if choice=="1":
        chars=string.ascii_letters
    elif choice=="2":
        chars=string.ascii_letters+string.digits
    else:
        chars=string.ascii_letters+string.digits+string.punctuation
    
    length="".join(random.choice(chars) for _ in range(length))
    print("\nHere’s your password:",length)

generate_password()
