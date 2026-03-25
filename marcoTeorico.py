from colorama import Fore, Back


def MARCOTEORICO():
     print("")
     print(Fore.BLUE + "======== MENU MARCO TEORICO ========")
     print("")
     print(Fore.LIGHTWHITE_EX+ "1. Para qué sirve el distanciamiento entre cada persona")
     print(Fore.LIGHTWHITE_EX+ "2. Por qué saber el número de personas en un lugar")
     print(Fore.LIGHTWHITE_EX+ "3. Explicación del proyecto")
     print("")
     numeroMenu1 = float(input(Fore.LIGHTWHITE_EX + "Que quieres conocer acerca del marco teorico: "))
     print(Fore.RESET)

     if numeroMenu1 == 1:
          print("")
          print(Fore.LIGHTWHITE_EX+"Reducir la propagación de enfermedades contagiosas al limitar el contacto directo y disminuir la exposición a partículas respiratorias, ")
          print(Fore.LIGHTWHITE_EX+"ya que ésta medida ayuda a aplanar la curva de contagios, evitando la sobrecarga de los sistemas de salud y protegiendo a grupos vulnerables. ")
          print("")
     if numeroMenu1 == 2:
          print("")
          print(Fore.LIGHTWHITE_EX+"Sirve para la planificación de recursos, seguridad, gestión de infraestructuras y toma de decisiones estratégicas.")
          print("")
     if numeroMenu1 == 3:
          print("")
          print(Fore.LIGHTWHITE_EX+"Se revisa cuánta distancia hay entre cada persona en un lugar y el número de personas que hay en ese mismo lugar.")