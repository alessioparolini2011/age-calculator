import datetime

def main():
    
    
    def ager():
        
        #ottengo la data attuale
        
        today = datetime.date.today()
        print(f"Oggi è il {today.strftime('%d/%m/%Y')}! Controlliamo la tua età.\n")

        # 1. Acquisizione dell'età dichiarata con validazione 
        
        while True:
            try:
                eta_dichiarata = int(input("Quanti anni hai? "))
                if 0 <= eta_dichiarata <= 120:
                    break
                print("Inserisci un'età reale (tra 0 e 120).")
            except ValueError:
                print("Errore: inserisci un numero intero valido.")

        # 2. Acquisizione e validazione della data di nascita
        while True:
            data_str = input("Inserisci la tua data di nascita in formato GG/MM/AAAA: ")
            
            try:
                info = data_str.split("/")
                if len(info) != 3:
                    print("Formato errato. Usa gli slash (es. 15/08/2011).")
                    continue
                    
                giornoU = int(info[0])
                meseU = int(info[1])
                annoU = int(info[2])
                
                # Creazione oggetto data grazie a date time
                data_nascita = datetime.date(annoU, meseU, giornoU)
                
                # Controllo logico: niente viaggi nel tempo
                if data_nascita > today:
                    print("Non puoi essere nato nel futuro!")
                    continue
                    
                break 

            except ValueError:
                print("I dati inseriti non compongono una data valida. Riprova.")

        # Usando gli attributi di datetime sottraiamo l'anno
        eta_reale = today.year - data_nascita.year
        
        # Uso una tupla booleana per controllare tutto cone eleganza
        ha_compiuto_gli_anni = (today.month, today.day) >= (data_nascita.month, data_nascita.day)
        
        if not ha_compiuto_gli_anni:
            eta_reale -= 1 # Se il compleanno non c'è ancora stato, toglie un anno in modo pulito.

        # 3. Riscontro finale lineare e leggibile
        if eta_reale == eta_dichiarata:
            print(f"\n[SUCCESSO] Età confermata! I tuoi conti tornano: hai {eta_reale} anni.")
        else:
            print(f"\n[ATTENZIONE] I conti non tornano: dai tuoi dati risulti avere {eta_reale} anni, non {eta_dichiarata}!")

    ager()

main()