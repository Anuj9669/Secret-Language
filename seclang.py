import random
import string
def restart(flag):
    x = input("Continue?(y)")
    y = x.lower()
    if y == "y":
                    flag = True
    else:
                    flag = False
                    print("Sayonara!")
    return(flag)
print("Secret Languague Program!")
flag = True


while flag:
    word = ""
    output = ""
    print("1.Encode 2.Decode")
    eod = int(input(("Input your choice:")))
    if eod == 1:
        enc = input("Enter word encode:")
        leng = len(enc)
        
        if leng <= 3:
            word = enc[::-1]
            print("Output:",word)
            restart(flag)
            
            
        else:


            fir_word = enc[0]
            for encoded in enc[1:]:
                word += encoded
            en_word = word+ fir_word
            lrandom_lett = (''.join(random.choices(string.ascii_lowercase, k=3)))
            rrandom_lett = (''.join(random.choices(string.ascii_lowercase, k=3)))
            encoded_word = lrandom_lett+en_word+rrandom_lett
            print("Output:", encoded_word)
            restart(flag)
            
    if eod == 2:
        dec = input("Input word to decode:")
        leng = len(dec)
        if leng <= 3:
            word = dec[::-1]
            print("Output:",word)
            restart(flag)
            
        else:
            if leng < 10:
                print("Invalid! Ousider Alert!")
                restart(flag)
                
            else:
                i = leng - 3
                for decoded in dec[3:i]:
                 word += decoded
                 
                last_letter = word[-1]
                output = last_letter + word[:-1]
                print("Output:",output)
                restart(flag)
                




            

        
        
        

