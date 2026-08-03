import datetime

def main():
    
    def ager():
        
        # ottengo la data attuale
        
        today = datetime.date.today()
        print(f"Today is {today.strftime('%d/%m/%Y')}! Let's check your age.\n")

        # 1. Acquisizione dell'età dichiarata con validazione 
        
        while True:
            try:
                eta_dichiarata = int(input("How old are you? "))
                if 0 <= eta_dichiarata <= 120:
                    break
                print("Please enter a valid age (between 0 and 120).")
            except ValueError:
                print("Error: please enter a valid whole number.")

        # 2. Acquisizione e validazione della data di nascita
        while True:
            data_str = input("Enter your date of birth in DD/MM/YYYY format: ")
            
            try:
                info = data_str.split("/")
                if len(info) != 3:
                    print("Incorrect format. Use slashes (e.g., 15/08/2011).")
                    continue
                    
                giornoU = int(info[0])
                meseU = int(info[1])
                annoU = int(info[2])
                
                # Creazione oggetto data grazie a date time
                data_nascita = datetime.date(annoU, meseU, giornoU)
                
                # Controllo logico: niente viaggi nel tempo
                if data_nascita > today:
                    print("You can't be born in the future!")
                    continue
                    
                break 

            except ValueError:
                print("The data entered does not form a valid date. Please try again.")

        # Usando gli attributi di datetime sottraiamo l'anno
        eta_reale = today.year - data_nascita.year
        
        # Uso una tupla booleana per controllare tutto con eleganza
        ha_compiuto_gli_anni = (today.month, today.day) >= (data_nascita.month, data_nascita.day)
        
        if not ha_compiuto_gli_anni:
            eta_reale -= 1 # Se il compleanno non c'è ancora stato, toglie un anno in modo pulito.

        # 3. Riscontro finale lineare e leggibile
        if eta_reale == eta_dichiarata:
            print(f"\n[SUCCESS] Age verified! Your numbers match: you are {eta_reale} years old.")
        else:
            print(f"\n[WARNING] The numbers don't match: based on your data, you are {eta_reale} years old, not {eta_dichiarata}!")


        return eta_reale, data_nascita

    
    ager()



main()