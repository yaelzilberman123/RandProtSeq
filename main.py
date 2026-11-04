import random as rand 

valid_amino_acids = {
    "A", "V", "L", "I", "P", "F", "M", "W", "G", "C",
    "N", "Q", "S", "T", "Y",
    "K", "R", "H",
    "D", "E"}

amino_acids = {
"Hydrophobicity": ["A", "V", "L", "I", "P", "F", "M", "W", "G", "C"],
    "polar": ["N", "Q", "S", "T", "Y"],
    "positive": ["K", "R", "H"],
    "negetive": ["D", "E"]
}

len_prot = 150

# 2. מילון המונים (שימי לב שהורדנו 1 מ-Hydrophobicity כי ה-M הראשונה כבר תפסה מקום)


# 3. רשימת שמות הקבוצות שאותה נגריל

types_list = ["Hydrophobicity", "polar", "positive", "negetive"]



amount_prot=int(input("Please indicate how many random protein sequences you need (1-1000)?"))
if ((amount_prot<1000)&(amount_prot>0)):
    with open("Out_RandProtSeq.txt", "w") as file:
        for prot in range (int(amount_prot)):
            Protein_design="M"

            counts = {
            "Hydrophobicity": (len_prot * 50) / 100 - 1, 
            "polar": (len_prot * 30) / 100, 
            "positive": (len_prot * 10) / 100, 
            "negetive": (len_prot * 10) / 100
            }



            if ((counts["Hydrophobicity"]+counts["positive"])+(counts["polar"]+counts["negetive"])==len_prot-1):
                while len(Protein_design) < len_prot:
                    chosen_type=rand.choice(types_list)
                    if ( counts[chosen_type]>0):
                        counts[chosen_type]-= 1
                        Protein_design=Protein_design+rand.choice(amino_acids[chosen_type])
                    

                
                print(len(Protein_design))
                if (len(Protein_design)==len_prot):
                    is_valid = all(aa in valid_amino_acids for aa in Protein_design)  
                    if is_valid:
                        file.write(f">Rand_Prot{prot+1}\n")
                        file.write(Protein_design+"\n")
                    else:
                        file.write("not valid string")
                        
                else:
                    file.write(" not the right lenght ")

else:
    print("invalid amount, choose a number between 1-1000")