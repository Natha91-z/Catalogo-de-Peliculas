import os


class servicioPeliculas:
    
    def __init__(self):
        self.nombre_archivo = 'peliculas.txt'
        
    def agregar_pelicula(self, pelicula):
        with open(self.nombre_archivo, 'a', encoding='utf8') as archivo:
            archivo.write(pelicula.nombre + '\n') 
            
    def listar_peliculas(self):
        with open(self.nombre_archivo, 'r', encoding='utf8') as archivo:
            print(' Lista de Peliculas')
            print(archivo.read())
            
    def eliminar_peliculas(self):
        os.remove(self.nombre_archivo)
        print(f'Archivo {self.nombre_archivo} eliminado')