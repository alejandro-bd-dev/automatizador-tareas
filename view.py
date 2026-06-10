import customtkinter as ctk
import calendar
from datetime import datetime
from model import agregar_tarea, tareas_completadas, tareas_hoy, tareas_vencidas, escribir_tareas, leer_tareas, tareas


def ventana_principal():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    ventana = ctk.CTk()
    ventana.title("Your tasks")
    screen_width=ventana.winfo_screenwidth()
    screen_height=ventana.winfo_screenheight()
    x = (screen_width-1600)//2
    y = (screen_height-1000)//2
    ventana.geometry(f"1600x1000+{x}+{y}")
    ventana.resizable(True, True)
    ventana.grid_columnconfigure((0,1,2),weight=1)
    
    ctk.CTkLabel(
        ventana,
        text="YOUR TASKS",
        text_color="#A200FF" ,       
        font=ctk.CTkFont(size=30, weight = "bold")
    ).grid(row=0, column=0, columnspan=3, pady=(40,80))

    completadas=ctk.CTkFrame(
        ventana,
        width=250, height=150,
        fg_color="#BEE9B3"      
    )
    completadas.grid(row=1, column=0, padx=(80, 20), pady=20, sticky="w")
    completadas.pack_propagate(False)
    completadas.bind("<Button-1>", lambda event: lista_tareas("Tareas Completadas", "#BEE9B3", tareas_completadas()))
    ctk.CTkLabel(
        completadas,
        text="Tareas Completadas", 
        font=ctk.CTkFont(size=14, weight="bold"),
        text_color="black"
    ).pack(pady=10)
    
    

    hoy=ctk.CTkFrame(
        ventana, 
        width = 250, height=150,
        fg_color="#EBEEC4" 
    )
    hoy.grid(row=1, column=1, padx= 20, pady=20)
    hoy.pack_propagate(False)
    hoy.bind("<Button-1>", lambda event:lista_tareas("Tareas de Hoy", "#EBEEC4"  , tareas_hoy()))

    ctk.CTkLabel(
        hoy,
        text="Tareas de Hoy",
        font=ctk.CTkFont(size=14, weight="bold"),
        text_color="black"
    ).pack(pady=10)

    vencidas=ctk.CTkFrame(
        ventana, 
        width=250, height=150,
        fg_color="#F0A5A5"
    )
    vencidas.grid(row=1, column=2, padx=(20, 80), pady=20, sticky="e")
    vencidas.pack_propagate(False)
    vencidas.bind("<Button-1>", lambda event: lista_tareas("Tareas Vencidas", "#F0A5A5" , tareas_vencidas()))

    ctk.CTkLabel(
        vencidas,
        text="Tareas Vencidas",
        font=ctk.CTkFont(size=14, weight="bold"),
        text_color="black"
    ).pack(pady=10)

    def ver_detalles(tarea):
        ventana_detalle = ctk.CTkToplevel()
        ventana_detalle.title("Detalles")
        screen_width=ventana_detalle.winfo_screenwidth()
        screen_height=ventana_detalle.winfo_screenheight()
        x=(screen_width-460)//2
        y=(screen_height-640)//2
        ventana_detalle.geometry(f"460x640+{x}+{y}")
        ventana_detalle.resizable(False, False)
        ventana_detalle.grab_set()

        ctk.CTkLabel(
            ventana_detalle,
            text=tarea["titulo"],
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="gray"
        ).pack(padx=50, pady=30)

        ctk.CTkLabel(
            ventana_detalle,
            text=tarea["descripcion"],
            font=ctk.CTkFont(size=14),
            text_color="gray"
        ).pack(pady=45)

        ctk.CTkLabel(
            ventana_detalle,
            text=tarea["fecha"],
            font=ctk.CTkFont(size=14),
            text_color="gray"
        ).pack(pady=30)

        ctk.CTkLabel(
            ventana_detalle,
            text=tarea["hora"],
            font=ctk.CTkFont(size=14),
            text_color="gray"
        ).pack(pady=30)

        ctk.CTkLabel(
            ventana_detalle,
            text=tarea["prioridad"],
            font=ctk.CTkFont(size=14),
            text_color="gray"
        ).pack(pady=50)    

        def completar():

            tarea["realizada"] = True
            escribir_tareas()
            actualizar_vista()
            actualizar_calendario()
            ventana_detalle.destroy()

        ctk.CTkButton(
            ventana_detalle,
            text="COMPLETADO",
            width=320, height=50,
            font=ctk.CTkFont(size=15, weight="bold"),
            fg_color="#02CC78",
            hover_color="#6DF3BB",
            command=completar
        ).pack(pady=30)

    def lista_tareas(titulo, color, lista):
        
        ventana_lista=ctk.CTkToplevel(fg_color=color)
        ventana_lista.title(titulo)
        screen_width=ventana_lista.winfo_screenwidth()
        screen_height=ventana_lista.winfo_screenheight()
        x=(screen_width-460)//2
        y=(screen_height-640)//2
        ventana_lista.geometry (f"460x640+{x}+{y}")
        ventana_lista.resizable(True, True)
        ventana_lista.grab_set()

        for tarea in lista:
            label=ctk.CTkLabel(
                ventana_lista,
                text=f"• {tarea['titulo']}",
                font=ctk.CTkFont(size=14),
                text_color="gray"            
            )
            label.pack(padx=5, pady=8)
            label.bind("<Button-1>", lambda event, t=tarea: ver_detalles(t))                       



    def actualizar_vista():

        for widget in completadas.winfo_children()[1:]:
            widget.destroy()
        for widget in hoy.winfo_children()[1:]:
            widget.destroy()
        for widget in vencidas.winfo_children()[1:]:
            widget.destroy()        
        
        lista_completada=tareas_completadas()
        for tarea in lista_completada:
            label = ctk.CTkLabel(
                completadas,
                text=f"• {tarea['titulo']}",
                font=ctk.CTkFont(size=12),
                text_color="gray",
                cursor="hand2"
            )
            label.pack(anchor="w", padx=15)
            label.bind("<Button-1>", lambda event, t=tarea: ver_detalles(t))
            label.bind("<Enter>", lambda event, l=label: label.configure(text_color="blue"))
            label.bind("<Leave>", lambda event, l=label: label.configure(text_color="gray"))

        lista_hoy=tareas_hoy()
        for tarea in lista_hoy:
            label=ctk.CTkLabel(
                hoy,
                text=f"• {tarea['titulo']}",
                font=ctk.CTkFont(size=12),
                text_color="gray",
                cursor="hand2"
            )
            label.pack(anchor="w", padx=15)
            label.bind("<Button-1>", lambda event, t=tarea: ver_detalles(t))

        lista_vencida=tareas_vencidas()
        for tarea in lista_vencida:
            label=ctk.CTkLabel(
                vencidas,
                text=f"• {tarea['titulo']}",
                font=ctk.CTkFont(size=12),
                text_color="gray",
                cursor="hand2"
            )
            label.pack(anchor="w", padx=15)
            label.bind("<Button-1>", lambda event, t=tarea: ver_detalles(t))    

    def actualizar_calendario():
        for widget in calendario.winfo_children()[7:]:
            widget.destroy()

        semanas=calendar.monthcalendar(datetime.now().year, datetime.now().month)

        for fila, semana in enumerate (semanas):
            for columna, dia in enumerate(semana):
                if dia !=0:
                    bordes=ctk.CTkFrame(
                        calendario,
                        fg_color="white",
                        border_width=1, border_color="#1373E0"
                    )
                    bordes.grid(row=fila+1, column=columna, padx=1, pady=1, sticky="nsew")
                    bordes.pack_propagate(False)
                    
                    ctk.CTkLabel(
                        bordes,
                        text=dia,
                        font=ctk.CTkFont(size=10),
                        text_color="gray"
                    ).pack(anchor="nw", padx=5, pady=2)

                    contador = 0

                    for comparacion in tareas:
                        if comparacion["fecha"] == f"{dia:02d}/{datetime.now().month:02d}/{datetime.now().year}" and contador < 2 and comparacion["realizada"]==False and dia >= datetime.now().day :
                            titulo=comparacion["titulo"]
                            if len(titulo)>12:
                                titulo=titulo[:12]+"..."
                            label=ctk.CTkLabel(
                            bordes,
                            text= f"• {titulo}",
                            font=ctk.CTkFont(size=11),
                            text_color="gray",
                            cursor="hand2"
                            )
                            label.pack(anchor="nw", padx=5, pady=0)
                            label.bind("<Button-1>", lambda event, t=comparacion: ver_detalles(t))

                            contador = contador + 1


    def registrar_nueva_tarea():
        ventana_tarea=ctk.CTkToplevel()
        ventana_tarea.title("Tarea")
        screen_width=ventana_tarea.winfo_screenwidth()
        screen_height=ventana_tarea.winfo_screenheight()
        x=(screen_width-460)//2
        y=(screen_height-640)//2
        ventana_tarea.geometry(f"460x640+{x}+{y}")
        ventana_tarea.resizable(True, True)
        ventana_tarea.grab_set()

        ctk.CTkLabel(
            ventana_tarea,
            text="Nueva Tarea",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#3285E4"
        ).pack(pady=(30, 20))

        campo_titulo=ctk.CTkEntry(
            ventana_tarea,
            width=320, height=40,
            placeholder_text="TITULO",
            justify="center"
        )
        campo_titulo.pack(pady=(0, 30))  

        campo_descripcion=ctk.CTkEntry(
            ventana_tarea,
            width=320, height=40,
            placeholder_text="DESCRIPCIÓN",
            justify="center"
        )
        campo_descripcion.pack(pady=(0, 30))  

        ctk.CTkLabel(
            ventana_tarea,
            text="Fecha",
            font=ctk.CTkFont(size=13),
            text_color="gray"
        ).pack(anchor="w", padx=50)

        campo_fecha = ctk.CTkEntry(
            ventana_tarea,
            width=320, height=40,
            placeholder_text="DD/MM/AAAA",
            justify="center"
        )
        campo_fecha.pack(pady=(0, 30))
        campo_fecha.insert(0, datetime.today().strftime("%d/%m/%Y"))

        ctk.CTkLabel(
            ventana_tarea,
            text="Hora",
            font=ctk.CTkFont(size=13),
            text_color="gray"
        ).pack(anchor="w", padx=50)

        campo_hora=ctk.CTkEntry(
            ventana_tarea,
            width=320, height=40,
            placeholder_text="HH:MM",
            justify="center"        
        )
        campo_hora.pack(pady=(0, 30))
        campo_hora.insert(0, datetime.now().strftime("%H:%M"))

        ctk.CTkLabel(
            ventana_tarea,
            text="Prioridad",
            font=ctk.CTkFont(size=13),
            text_color="gray"
        ).pack(anchor="w", padx=50)

        campo_prioridad=ctk.CTkOptionMenu(
            ventana_tarea,
            width=320, height=40,
            values=["Alta", "Media", "Baja"]
        )
        campo_prioridad.pack(pady=(0, 60))

        def guardar():
            titulo=campo_titulo.get()
            descripcion=campo_descripcion.get()
            fecha=campo_fecha.get()
            hora=campo_hora.get()
            prioridad=campo_prioridad.get()

            agregar_tarea(titulo,descripcion,fecha,hora,prioridad,False)
            escribir_tareas()
            actualizar_vista()
            actualizar_calendario()
            ventana_tarea.destroy()

        ctk.CTkButton(
            ventana_tarea,
            text="Guardar Tarea",
            width=320, height=50,
            font=ctk.CTkFont(size=15, weight="bold"),
            fg_color="#3285E4",
            hover_color="#82A7D1",
            command=guardar
        ).pack(pady=(0,30))

    ctk.CTkButton(
        ventana,
        text="Nueva Tarea",
        width=320, height=50,
        font=ctk.CTkFont(size=15, weight="bold"),
        fg_color="#91B5E4",
        command=registrar_nueva_tarea
    ).grid(row=2, column=0, columnspan=3, pady=(60, 20))

    leer_tareas()

    calendario=ctk.CTkFrame(
        ventana,
        width=840, height=500,
        fg_color="#F0F0F0"
    )

    calendario.grid(row=3, column=0, columnspan=3, pady=(40,20))
    calendario.grid_propagate(False)
    calendario.grid_columnconfigure((0,1,2,3,4,5,6), weight=1, uniform="cal")
    calendario.grid_rowconfigure((1,2,3,4,5), weight=1, uniform="cal")
    
    dias = ["Lun", "Mar", "Mie", "Jue", "Vie", "Sab", "Dom"]

    for i, dia in enumerate (dias):
        ctk.CTkLabel(            
            calendario,
            text=dia,
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="black"
        ).grid(row=0,column=i)               

 
    actualizar_vista()
    actualizar_calendario()
    ventana.mainloop()

   


