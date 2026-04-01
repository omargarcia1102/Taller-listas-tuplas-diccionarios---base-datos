class Base_datos:
    def __init__(self):
        self.lista_botellas=[]


    def agregar_botella(self,objbotella):
        self.lista_botellas.append(objbotella)
        print("Botella guardada")
    

    def mostrar_todo(self):
        if not self.lista_botellas:
            print("La base de datos esta vacia")
        else:
            for i in range(len(self.lista_botellas)):
                botella = self.lista_botellas[i]
                print(f"Indice {i}: {botella.mostrar_info()}")


    def actualizar_botella(self, indice, nuevo_material, nueva_capacidad):
        if 0 <= indice < len(self.lista_botellas):
            botella = self.lista_botellas[indice]

            botella.set_material(nuevo_material)
            botella.set_capacidad(nueva_capacidad)

            print(f"Registro {indice} actualizado.")
        else:
            print("No existe ese indice.")



    def eliminar_botella(self, indice):
        if 0 <= indice < len(self.lista_botellas):
            self.lista_botellas.pop(indice)
            print(f"Se ha eliminado el registro del indice :{indice}")
        else:
            print("No se pudo eliminar, no existe ese indice.")
        