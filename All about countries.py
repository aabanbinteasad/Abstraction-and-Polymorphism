class Pakistan():
    
    def capital(self):
        print("\n PAKISTAN")
        print("Islamabad is the capital of Pakistan.\n")

    def language(self):
        print("The national language of Pakistan is Urdu.\n")

    def food(self):
        print("Nihari is the national dish of Pakistan.\n")

    def type(self):
        print("Pakistan is a developing country.\n")

class Turkey():

    def capital(self):
        print("\n TURKEY")
        print("Ankara is the capital of Turkey.\n")

    def language(self):
        print("The official language of Turkey is Turkish.\n")

    def food(self):
        print("Uru fasulye is the popular dish of Turkish\n")

    def type(self):
        print("Turkey is a developing country.\n")

class China():

    def capital(self):
        print("\n CHINA")
        print("Beijing is the capital of China.\n")

    def language(self):
        print("The official language of China is Mandarin.\n")

    def food(self):
        print("Peking duck is a famous dish of China.\n")

    def type(self):
        print("China is a developing country.\n")

obj_pak = Pakistan()
obj_tur = Turkey()
obj_chn = China()

for country in (obj_pak, obj_tur, obj_chn):
    country.capital()
    country.language()
    country.food()
    country.type()