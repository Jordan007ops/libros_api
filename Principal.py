from Libro_modelo import Libro_modelo
from Autor_modelo import autor_modelo
from libro_bd import base_datos_libro
from api_datos_autores import Api_lista_autores
import json

obj_api_autores = Api_lista_autores()
obj_bd = base_datos_libro()

obj_autor = autor_modelo("Jordan", "27/09/1996", "estadounidense")
lista_datos_autor = ["jordan", "Obras 20", "estadounidense"]
obj_libro1 = Libro_modelo("18/12/2020", "354 hojas",  "Narnia", "aventura")
lista_datos_libro = ["Narnia", "354 hojas", "aventura", "18 de diciembre"]
obj_libro2 = Libro_modelo("30/06/1994", "400 hojas", "Harry Potter" , "fantasia")
obj_api_autores.guardar_autores(lista_datos_autor)
obj_bd.guardar_libro(obj_libro1)
obj_bd.guardar_libro(obj_libro2)
obj_autor.ver_info()

api_response = {
	"autor": obj_autor.to_dict(),
	"libros": [obj_libro1.to_dict(), obj_libro2.to_dict()]
}

print(json.dumps(api_response, indent=4))



