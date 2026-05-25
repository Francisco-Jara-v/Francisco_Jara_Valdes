# -*- coding: utf-8 -*-

ram=4
disco=5
teclado=0
mouse=6
pantalla=3
webcam=2
impresora=8
import sys
import time
fecha = time.strftime("%d/%b/%y")

def principal():
    print("")
    global ram,disco,teclado,mouse,pantalla,webcam,impresora
    print("     MENU PRINCIPAL")
    print("---------------------------")
    print("1.-Agregar cantidad a un articulo")
    print("2.-Disminuir cantidad a un articulo")
    print("3.-Mostrar inventario")
    print("4.-Dejar inventario en 0")
    print("5.-Salir")
    print("")
    print("Ingrese una opcion")
    opcion=int(input())
    if opcion==1:
        agregar()
    elif opcion==2:
        eliminar()
    elif opcion==3:
        mostrar()
    elif opcion==4:
        ram = 0
        disco = 0
        teclado = 0
        mouse = 0
        pantalla = 0
        webcam = 0
        impresora = 0
        print("Ha quedado en 0")
        principal()
    elif opcion==5:
        salir()
    else:
        print("Opcion no valida")
        principal()


def agregar():
    print("")
    global ram,disco,teclado,mouse,pantalla,webcam,impresora
    print("     AGREGAR ARTICULOS     ")
    print("---------------------------")
    print("Seleccione una opcion para ")
    print("agregar del inventario")
    print("1.-Memoria RAM")
    print("2.-Disco Duro")
    print("3.-Teclado")
    print("4.-Mouse")
    print("5.-Pantalla")
    print("6.-Webcam")
    print("7.-Impresora")
    print("8.-Volver atras")
    print("")
    op=int(input("Ingrese una opcion: "))
    if op==1:
        r=int(input("Agregue cantidad de RAM: "))
        ram=ram+r
        agregar()
    elif op==2:
        dd = int(input("Agregue cantidad de Disco Duro: "))
        disco=disco+dd
        agregar()
    elif op==3:
        t = int(input("Agregue cantidad de Teclado: "))
        teclado=teclado+t
        agregar()
    elif op==4:
        m = int(input("Agregue cantidad de Mouse: "))
        mouse=mouse+m
        agregar()
    elif op==5:
        pant = int(input("Agregue cantidad de Pantalla: "))
        pantalla=pantalla+pant
        agregar()
    elif op==6:
        web = int(input("Agregue cantidad de Webcam: "))
        webcam=webcam+web
        agregar()
    elif op==7:
        imp = int(input("Agregue cantidad de Impresora: "))
        impresora=impresora+imp
        agregar()
    elif op==8:
        principal()
    else:
        print("Opcion no valida")
        agregar()

def eliminar():
    print("")
    global ram,disco,teclado,mouse,pantalla,webcam,impresora
    print("     DISMINUIR ARTICULOS     ")
    print("---------------------------")
    print("Seleccione una opcion para ")
    print("disminuir del inventario")
    print("1.-Memoria RAM")
    print("2.-Disco Duro")
    print("3.-Teclado")
    print("4.-Mouse")
    print("5.-Pantalla")
    print("6.-Webcam")
    print("7.-Impresora")
    print("8.-Volver atras")
    print("")
    op2=int(input("Ingrese una opcion: "))
    if op2==1:
        r=int(input("Agregue cantidad a disminuir de RAM: "))
        ram=ram-r
        if ram!=0:
            print("Solo quedan 0 RAM")
        eliminar()
    elif op2==2:
        dd = int(input("Agregue cantidad a disminuir de Disco Duro: "))
        disco=disco-dd
        if disco!=0:
            print("Solo quedan 0 Disco Duro")
        eliminar()
    elif op2==3:
        t = int(input("Agregue cantidad a disminuir de Teclado: "))
        teclado=teclado-t
        if teclado!=0:
            print("Solo quedan 0 Teclado")
        eliminar()
    elif op2==4:
        m = int(input("Agregue cantidad a disminuir de Mouse: "))
        mouse=mouse-m
        if mouse!=0:
            print("Solo quedan 0 Mouse")
        eliminar()
    elif op2==5:
        pant = int(input("Agregue cantidad a disminuir de Pantalla: "))
        pantalla=pantalla-pant
        if pantalla!=0:
            print("Solo quedan 0 Pantalla")
        eliminar()
    elif op2==6:
        web = int(input("Agregue cantidad a disminuir de Webcam: "))
        webcam=webcam-web
        if webcam!=0:
            print("Solo quedan 0 Webcam")
        eliminar()
    elif op2==7:
        imp = int(input("Agregue cantidad a disminuir de Impresora: "))
        impresora=impresora-imp
        if impresora!=0:
            print("Solo quedan 0 Impresoras")
        eliminar()
    elif op2==8:
        principal()
    else:
        print("Opcion no valida")
        eliminar()



def salir():
    r = input("¿Desea salir del programa?(1 = si - 2 = Vuelve a menu principal)  ")
    if r == 1:
        print("Hasta pronto")
        sys.exit()
    elif r == 2:
        principal()
    else:
        print("Porfavor ingrese una opcion")
        print("")
        salir()

def mostrar():
    stock=ram+disco+teclado+mouse+pantalla+webcam+impresora
    print("Fecha: "+str(fecha))
    print("Articulos                Cantidad")
    print("Memoria RAM              "+str(ram))
    print("Memoria Disco Duro       "+str(disco))
    print("Memoria Teclado          "+str(teclado))
    print("Memoria Mouse            "+str(mouse))
    print("Memoria Pantalla         "+str(pantalla))
    print("Memoria Webcam           "+str(webcam))
    print("Memoria Impresora        "+str(impresora))
    print("")
    print("Total Stock              "+str(stock))
    print("")
    print("Presione 1 para volver al menu principal")
    salir()
principal()