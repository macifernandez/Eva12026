protocolo = input("¿De qué protocolo desea conocer la Distancia Administrativa? (OSPF, RIP, EIGRP, BGP): ").upper()

# if / elif / else
if protocolo == "OSPF":
    Distancia_Administrativa = 110
    print(f"El protocolo {protocolo} tiene una Distancia Administrativa por defecto de {Distancia_Administrativa}.")

elif protocolo == "RIP":
    Distancia_Administrativa = 120
    print(f"El protocolo{protocolo} tiene una Distancia Administrativa por defecto de {Distancia_Administrativa}.")

elif protocolo == "EIGRP":
    Distancia_Administrativa = 90
    print(f"El protocolo {protocolo} tiene una Distancia Administrativa por defecto de {Distancia_Administrativa}.")

elif protocolo == "BGP":
    Distancia_Administrativa = 20
    print(f"El protocolo {protocolo} tiene una Distancia Administrativa por defecto de {Distancia_Administrativa}.")

else:
    print(f"ups,protocolo'{protocolo}' no se encuentra en nuestra base de datos.")