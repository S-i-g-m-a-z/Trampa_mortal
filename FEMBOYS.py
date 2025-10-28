
#Esta versión del programa solo simula que elimina y apaga la pantalla, no les voy a enseñar a borrar usuarios de Windows 💀 

from PIL import Image
import customtkinter as c
import time
import threading
import ctypes
import os
import sys

usuario = os.getenv('USERNAME') #obtiene el usuario de windows

def afirmativo(): #función para cuando le dan "sí"
    
    for widget in ventana.winfo_children(): #elimina los widgets que estaban antes en la ventana
        widget.grid_forget()
        
    time.sleep(0.5)
    caiste_imagen =c.CTkImage(light_image= Image.open('caiste.jpg'), size = (180, 160))
    caiste = c.CTkLabel(ventana, image = caiste_imagen, text = '')
    caiste.grid(row = 0, column = 0, columnspan = 10)
    
    lista = [
        f'Eliminando: C:/Users/{usuario}/AppData/Roaming........',
        'Eliminando: C:/Windows/System32.....',
        'Eliminando: C:/Windows/SysWOW64...',
        'Eliminando: C:/Windows/WinSxS.......',
        'Eliminando: C:/Windows/Fonts......',
        'Eliminando: C:/Program Files',
        'Eliminando: C:/Program Files (x86).....',
        'Eliminando: C:/Users.....',
        'Eliminando: C:/Users/sigmaz/AppData/Local......'
    ]
    
    for numero, i in enumerate(lista):  #muestra poco a poco todos los elementos de la lista
        fila = 1 + numero
        time.sleep(0.4)
        def actualizar(texto = i, f = fila):
            label = c.CTkLabel(ventana, text = texto)
            label.grid( row = f, column = 0, columnspan = 2, sticky = 'w')
        ventana.after(1000, actualizar)
        
    time.sleep(4)
    apagar_pantalla()
    time.sleep(1)
    ventana.destroy()
    sys.exit() 
  
def negativo(): #función cuando le dan "no"
    pass

def hilo(): #usamos un hilo para que no se congele la ventana
    hilo = threading.Thread(target= afirmativo)
    hilo.start()  

def apagar_pantalla(): #apaga la pantalla, solo hay que presionar cualquier tecla para encenderla de nuevo
       ctypes.windll.user32.SendMessageW(0xFFFF, 0x0112, 0xF170, 2)   

ventana = c.CTk() #creamos la ventana
ventana.title('FEMBOYS HOT')
ventana.geometry('370x435')

for i in range(11): #establecemos filas y columnas para hacerlo responsive
    ventana.rowconfigure(i, weight=1)
    ventana.columnconfigure(i, weight=1)
    
c.set_appearance_mode('dark')
c.set_default_color_theme('blue')

label1 = c.CTkLabel(ventana, text = 'FEMBOYS HOT LISTOS PARA TI', font = ('Arial', 17, 'bold'))
label1.grid(row = 1, column = 4, columnspan = 4)
label2 = c.CTkLabel(ventana, text = '¿QUIERES CONOCERLOS?', font = ('Arial', 17, 'bold'))
label2.grid(row =2, column = 4, columnspan = 4)
femboys_imagen = c.CTkImage(light_image= Image.open('femboy.png'), size = (285, 280))
femboys = c.CTkLabel(ventana, image = femboys_imagen, text = '')
femboys.grid(row = 3, column = 4, columnspan = 4, sticky = 'nsew', padx = 5, pady = 5)
boton_si = c.CTkButton(ventana,text = 'SÍ', command = hilo, fg_color='#1E90FF', hover_color='#104E8B', width=155, height = 35, font = ('Arial', 17, 'bold'))
boton_si.grid(row = 4, column = 4, columnspan = 2)
boton_no = c.CTkButton(ventana, text = 'NO', command = negativo, fg_color="#FF1E1E", hover_color="#8B1010", width=155, height = 35, font = ('Arial', 17, 'bold'))
boton_no.grid(row = 4, column = 6, columnspan = 2)
ventana.mainloop()