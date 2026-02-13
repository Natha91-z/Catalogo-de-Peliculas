from pelicula import Pelicula
from servicio_peliculas import servicioPeliculas


class AppCatalogoPeliculas:
    
    def __init__(self):
        self.servicio_peliculas = servicioPeliculas()
        
    def mostrar_menu(self):
        print(' App Catalogo Peliculas')
        while True:
            try:
                print('1. Agregar Pelicula')
                print('2. Listar Peliculas')
                print('3. Eliminar Peliculas')
                print('4. Salir')
                opcion = int(input('Seleccione una opcion: '))
                
                if opcion == 1:
                    nombre_pelicula = input('Ingrese el nombre de la pelicula: ')
                    pelicula = Pelicula(nombre_pelicula)
                    self.servicio_peliculas.agregar_pelicula(pelicula)
                elif opcion == 2:
                    self.servicio_peliculas.listar_peliculas()
                elif opcion == 3:
                    self.servicio_peliculas.eliminar_peliculas()
                elif opcion == 4:
                    print('Saliendo del programa...')
                    break
                else:
                    print('Opcion no valida, intente nuevamente.')
            
            except ValueError:
                print('Entrada no valida, por favor ingrese un numero.')
            except Exception as e:
                print(f'Error: {e}')    
                 
if __name__ == '__main__':
    app = AppCatalogoPeliculas()
    app.mostrar_menu()