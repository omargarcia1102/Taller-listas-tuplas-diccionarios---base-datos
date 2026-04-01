from Base_datos import Base_datos
from Plastico import BotellaP
from Vidrio import BotellasV

db = Base_datos()

def menu():
    continuar = True
    
    while continuar:
        print("\n" + "="*30)
        print("  SISTEMA DE BOTELLAS")
        print("="*30)
        print("1. Agregar Botella de Plastico")
        print("2. Agregar Botella de Vidrio")
        print("3. Mostrar Inventario")
        print("4. Actualizar el material y capacidad")
        print("5. Eliminar Botella")
        print("6. Salir")
        
        opcion = input("\nInserte la opcion: ")

        if opcion == "1":
            m = input("Material: ")
            c = input("Capacidad: ")
            f = input("Forma: ")
            t = input("Tipo de Tapa: ")
            
            nueva_bp = BotellaP(m, c, f, t)
            db.agregar_botella(nueva_bp)

        elif opcion == "2":
            m = input("Material: ")
            c = input("Capacidad: ")
            d = input("Diseño: ")
            g = input("Grabados: ")
           
            nueva_bv = BotellasV(m, c, d, g)
            db.agregar_botella(nueva_bv)

        elif opcion == "3":
            db.mostrar_todo()

        elif opcion == "4":
            db.mostrar_todo() 
            indi = int(input("\nIngrese el numero de indice para actualizar: "))
            n_mat = input("Inserte Nuevo Material: ")
            n_cap = input("Inserte Nueva Capacidad: ")
            db.actualizar_botella(indi, n_mat, n_cap)

        elif opcion == "5":
            db.mostrar_todo()
            indi = int(input("\nIngrese el numero de indice para eliminar: "))
            db.eliminar_botella(indi)

        elif opcion == "6":
            print("Programa finalizado ")
            break
        
        else:
            print("Ingrese una opcion valida")

if __name__ == "__main__":
    menu()