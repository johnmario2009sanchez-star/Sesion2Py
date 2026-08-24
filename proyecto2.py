print("===================================")
print("\tSISTEMA DE CONTROL DE NOTAS")
print("===================================")
sumanotas=0
cantidadcursos=0
notamax=-1
notamin=21
cursomayor=""
cursomenor=""
continuar="s"
reportenotas=""
while continuar.lower() =="s":
    print ("Curso Nro", (cantidadcursos+1))
    curso=input("Ingresar el curso: ")
    nota=float(input("Ingresar nota[0-20]: "))
    if nota<0 or nota>20 or curso=="":
        print("Error: La nota es entre 0 y 20 y el curso no puede estar vacio")
    else:
        sumanotas+=nota
        cantidadcursos+=1
        
        reportenotas+=f"{curso}: {nota}\n"
        #maxima
        if nota>notamax:
            notamax=nota
            cursomayor=curso
        
        #minima
        if nota<notamin:
            notamin=nota
            cursomenor=curso
            print("Registro Exitoso!");

    continuar=input("Desea continuar? (s/n): ")
print("================================");
print("\tREPORTE DE NOTAS")
print("================================")

prom=sumanotas/cantidadcursos

print("Cursos:\n", reportenotas)
print("Cursos evaludados: " ,cantidadcursos)
print("Promedio: ", prom)
print("La nota maxima: ", cursomayor, " ", notamax)
print("La nota maxima: ", cursomenor, " ", notamin)

if prom>=13:
    print("Condicion academica: Aprobado")
elif prom>=10.5:
    print("Condicion academica: Recuperacion")
else:
    print("Condicion academica: Reprobado")
    