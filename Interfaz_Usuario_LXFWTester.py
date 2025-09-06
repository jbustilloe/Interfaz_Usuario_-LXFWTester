import tkinter as tk
import serial
import time
import os
import numpy as np
import matplotlib.pyplot as plt
from tkinter import messagebox
from tkinter import ttk
from datetime import datetime
from fpdf import FPDF
from datetime import datetime

gTempDerr = 0
gContCharge = 0
gDeepDischarge = 0
gAllBatTests = 0
gAllTests = 0

frases = {
                11: "Error 11: Power Up Test #1 :: Error en la inicializacion de la luminaria con la batería conectada. ", 
                12: "Error 12: Power Up Test #1 :: Error en el encendido de la luminaria con la batería conectada.", 
                13: "Error 13: Power Up Test #1 :: Error en el apagado de la luminaria con la batería conectada.", 
                21: "Error 21: Power Up Test #2 :: Error en la inicializacion y encendido de la luminaria.", 
                22: "Error 22: Power Up Test #2 :: Error al apagar la luminaria con el interruptor.", 
                31: "Error 31: Power Up Test #3 :: Error al inicializar la luminaria con la batería desconectada.", 
                32: "Error 32: Power Up Test #3 :: Error al encender la luminaria con la batería desconectada.", 
                33: "Error 33: Power Up Test #3 :: Error en el apagado de la luminaria con la batería desconectada.", 
                34: "Error 34: Power Up Test #3 :: Error al poner a cargar la batería.", 
                41: "Error 41: Power Up Test #4 :: Comportamiento incorrecto al jugar con el interruptor con la batería desconectada.", 
                51: "Error 51: Power Up Test #5 :: Comportamiento incorrecto al jugar con el interruptor con la batería conectada.", 
                61: "Error 61: Test Push Button #1 :: Error al forzar emergencia pulsando el boton con el interruptor encendido.", 
                62: "Error 62: Test Push Button #1 :: Error al salir de la emergencia soltando el boton con el interruptor encendido.", 
                71: "Error 71: Test Push Button #2 :: Error al forzar emergencia pulsando el boton con el interruptor apagado.", 
                72: "Error 72: Test Push Button #2 :: Error al salir de la emergencia soltando el boton con el interruptor apagado.", 
                81: "Error 81: Test Push Button #3 :: Error al forzar emergencia pulsando el boton con la batería desconectada y el interruptor apagado.", 
                82: "Error 82: Test Push Button #3 :: Error al salir de la emergencia soltando el boton con la batería desconectada y el interruptor apagado.", 
                83: "Error 83: Test Push Button #3 :: Error al encender la luminaria encendiendo el interruptor.", 
                84: "Error 84: Test Push Button #3 :: Error al entrar en emergencia pulsando el boton con la luminaria encendida y la batería desconectada.", 
                85: "Error 85: Test Push Button #3 :: Error al salir de emergencia soltando el boton con la luminari encendida y la batería desconectada.", 
                91: "Error 91: Test Push Button #4 :: Error al forzar emergencia pulsando el boton con el interruptor apagado.", 
                92: "Error 92: Test Push Button #4 :: Tensión de la bateria agotada incorrecta al descargarla forzando emergencia con boton.", 
                93: "Error 93: Test Push Button #4 :: Error al salor de emergencia soltando el boton.", 
                101: "Error 101: Test Push Button #5 :: Error al forzar emergencia pulsando el boton con el interruptor encendido.", 
                102: "Error 102: Test Push Button #5 :: Tensión de la bateria agotada incorrecta al descargarla forzando emergencia con boton.", 
                103: "Error 103: Test Push Button #5 :: Error al salor de emergencia soltando el boton.", 
                111: "Error 111: Battery disconnection with test push button #1 :: Luminaria no actuo como debería tras pulsar el boton 10s. Estando el interruptor encendido.", 
                121: "Error 121: Battery disconnection with test push button #2 :: Luminaria no actuo como debería tras pulsar el boton 10s. Estando el interruptor apagado.", 
                131: "Error 131: Battery disconnection with test push button #3 :: Luminaria no actuo como debería tras pulsar el boton 10s. Estando en modo de emergencia.", 
                141: "Error 141: Battery disconnection with test push button #4 :: Luminaria no actuo como debería tras pulsar el boton 5 veces durante 2s. Estando en modo de emergencia.", 
                151: "Error 151: Battery disconnection with test push button #5 :: Los LEDs no se han apagado en menos de 3s tras mantener el boton pulsado. Estando en modo de emergencia. ", 
                161: "Error 161: Battery disconnection with test push button #6 :: Los LEDs se apagaron al pulsar el boton durante 2s. Estando en modo emergencia.", 
                171: "Error 171: Continous charge -> Intermittent Charge-> Autonomy :: La batería no carga correctamente.", 
                172: "Error 172: Continous charge -> Intermittent Charge-> Autonomy :: Carga intermitente no funciona tras 24h de carga.", 
                173: "Error 173: Continous charge -> Intermittent Charge-> Autonomy :: La batería no se descarga correctamente", 
                174: "Error 174: Continous charge -> Intermittent Charge-> Autonomy :: La batería se ha descargado mas rapido de lo esperado.", 
                175: "Error 175: Continous charge -> Intermittent Charge-> Autonomy :: ", 
                176: "Error 176: Continous charge -> Intermittent Charge-> Autonomy :: ", 
                181: "Error 181: Deep Discharge Battery: Cont Charge-> Inter Charge-> Autonomy :: ", 
                182: "Error 182: Deep Discharge Battery: Cont Charge-> Inter Charge-> Autonomy :: ", 
                183: "Error 183: Deep Discharge Battery: Cont Charge-> Inter Charge-> Autonomy :: ", 
                191: "Error 191: Autonomy auto-test :: ", 
                192: "Error 192: Autonomy auto-test :: ", 
                193: "Error 193: Autonomy auto-test :: ", 
                194: "Error 194: Autonomy auto-test :: ", 
                195: "Error 195: Autonomy auto-test :: ", 
                196: "Error 196: Autonomy auto-test :: ", 
                197: "Error 197: Autonomy auto-test :: ", 
                198: "Error 198: Autonomy auto-test :: ", 
                199: "Error 199: Autonomy auto-test :: ", 
                201: "Error 201: RED LED reset using push button :: ", 
                202: "Error 202: RED LED reset using push button :: ", 
                203: "Error 203: RED LED reset using push button :: ", 
                204: "Error 204: RED LED reset using push button :: ", 
                205: "Error 205: RED LED reset using push button :: ", 
                206: "Error 206: RED LED reset using push button :: ", 
                207: "Error 207: RED LED reset using push button :: ", 
                208: "Error 208: RED LED reset using push button :: ", 
                209: "Error 209: RED LED reset using push button :: ",
                211: "Error 211: Disconnection of Batteries with the Power Switch #1 :: ", 
                212: "Error 212: Disconnection of Batteries with the Power Switch #1 :: ", 
                213: "Error 213: Disconnection of Batteries with the Power Switch #1 :: ", 
                221: "Error 221: Disconnection of Batteries with the Power Switch #2 :: ", 
                222: "Error 222: Disconnection of Batteries with the Power Switch #2 :: ", 
                223: "Error 223: Disconnection of Batteries with the Power Switch #2 :: ", 
                231: "Error 231: Disconnection of Batteries with the Power Switch #3 :: ",  
                232: "Error 232: Disconnection of Batteries with the Power Switch #3 :: ", 
                233: "Error 233: Disconnection of Batteries with the Power Switch #3 :: ",  
                241: "Error 241: Temperature Derrating :: ", 
                242: "Error 242: Temperature Derrating :: ",
                250: "Error 250: HTR testing :: ", 
                251: "Error 251: HTR testing :: ", 
                252: "Error 252: HTR testing :: ", 
                253: "Error 253: HTR testing :: ",  
                254: "Error 254: HTR testing :: ", 
                255: "Error 255: HTR testing :: ",  
                256: "Error 256: HTR testing :: ",  
                257: "Error 257: HTR testing :: ", 
                258: "Error 258: HTR testing :: ", 
                259: "Error 259: HTR testing :: ", 
                261: "Error 261: Motion And Light Sensor :: ", 
                262: "Error 262: Motion And Light Sensor :: ", 
                263: "Error 263: Motion And Light Sensor :: ", 
                264: "Error 264: Motion And Light Sensor :: ", 
                265: "Error 265: Motion And Light Sensor :: ", 
                400: "Error 400: El Test Escogido No Existe"
                }
lista2 ={   1:" Power Up Test #1. Duración aproximada: 00:00:20",
            2:" Power Up Test #2. Duración aproximada: 00:00:16",
            3:" Power Up Test #3. Duración aproximada: 00:00:30",
            4:" Power Up Test #4. Duración aproximada: 00:00:08",
            5:" Power Up Test #5. Duración aproximada: 00:00:08",
            6:" Test Push Button #1. Duración aproximada: 00:00:15",
            7:" Test Push Button #2. Duración aproximada: 00:00:16",
            8:" Test Push Button #3. Duración aproximada: 00:00:35",
            9:" Test Push Button #4. Duración aproximada: 00:00:20",
            10:" Test Push Button #5. Duración aproximada: 00:00:30",
            11:" Battery Disconnect Using Test Push Button #1. Duración aproximada: 00:00:20",
            12:" Battery Disconnect Using Test Push Button #2. Duración aproximada: 00:00:16",
            13:" Battery Disconnect Using Test Push Button #3. Duración aproximada: 00:00:20",
            14:" Battery Disconnect Using Test Push Button #4. Duración aproximada: 00:00:45",
            15:" Battery Disconnect Using Test Push Button #5. Duración aproximada: 00:00:10",
            16:" Battery Disconnect Using Test Push Button #6. Duración aproximada: 00:00:12",
            17:" Continous charge -> intemitent charge -> Autonomy. Duración aproximada: 21:00:00",
            18:" Deep Discharge Battery: Continous charge -> intemitent charge -> Autonomy. Duración aproximada: 20:00:00",
            19:" Autonomy auto-test. Duración aproximada: 43:30:00",
            20:" Red LED testing using test button (Not implemented in the LX)",
            21:" Battery Disconection using power switch #1. Duración aproximada: 00:06:30",
            22:" Battery Disconection using power switch #2. Duración aproximada: 00:00:30",
            23:" Battery Disconection using power switch #3. Duración aproximada: 00:01:00",
            24:" Temperature Derating. Duración aproximada: 00:00:15",
            25:" Heater Testing. Duración aproximada: 00:01:30",
            26:" Motion And Light Sensor (Not implemented in the LX)",
            27:" All Power Up Tests. Duración aproximada: 00:01:25",
            28:" All Test Push Button. Duración aproximada: 00:02:00",
            29:" All Battery Disconnect Using Test Push Button Tests. Duración aproximada: 00:02:10",
            30:" All Battery Disconection using power switch. Duración aproximada: 00:08:00",
            31:" All Battery Autonomy Tests. Duración aproximada: 84:30:00"

}
class UARTApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("850x600")
        self.root.title("LX FIRMWARE TESTER")
        self.root.configure(bg='#d3d3d3')  # darker light grey background

        # Main title
        self.label = ttk.Label(self.root, text="LX FIRMWARE TESTER", font=('Roboto Bk', 22, 'bold'), background='#d3d3d3', foreground='#222222')
        self.label.pack(padx=10, pady=10)

        # Connection Frame
        self.frame1 = ttk.Frame(self.root, width=250, height=250, style="Custom.TFrame")
        self.frame1.place(x=30, y=50)

        self.text1 = ttk.Label(self.root, text="CONNECTION", font=('Roboto Bk', 12, 'bold'), style="Custom.TLabel")
        self.text1.place(x=40, y=60)

        self.ListBox1 = tk.Listbox(self.root, height=8, width=18, font=('Roboto', 10), bd=2, relief='groove')
        for i, com_port in enumerate(["COM1", "COM2", "COM3", "COM4", "COM5", "COM6", "COM7"], start=1):
            self.ListBox1.insert(i, com_port)
        self.ListBox1.place(x=40, y=90)

        self.text2 = ttk.Label(self.root, text="BAUD Rate:", font=('Roboto', 10), style="Custom.TLabel")
        self.text2.place(x=175, y=65)

        self.baud_rate = tk.IntVar()
        self.Rbt1 = ttk.Radiobutton(self.root, text="4800", variable=self.baud_rate, value=4800, style="Custom.TRadiobutton")
        self.Rbt1.place(x=180, y=90)
        self.Rbt2 = ttk.Radiobutton(self.root, text="9600", variable=self.baud_rate, value=9600, style="Custom.TRadiobutton")
        self.Rbt2.place(x=180, y=120)
        self.Rbt3 = ttk.Radiobutton(self.root, text="15200", variable=self.baud_rate, value=15200, style="Custom.TRadiobutton")
        self.Rbt3.place(x=180, y=150)
        self.Rbt4 = ttk.Radiobutton(self.root, text="19200", variable=self.baud_rate, value=19200, style="Custom.TRadiobutton")
        self.Rbt4.place(x=180, y=180)

        self.ConnectButton = ttk.Button(self.root, text="CONNECT", command=self.connect_microcontroller, style="Custom.TButton")
        self.ConnectButton.place(x=50, y=240, width=200, height=40)

        # Test Selection Frame
        self.frame2 = ttk.Frame(self.root, width=520, height=250, style="Custom.TFrame")
        self.frame2.place(x=300, y=50)

        self.text3 = ttk.Label(self.root, text="TEST SELECTION", font=('Roboto Bk', 12, 'bold'), style="Custom.TLabel")
        self.text3.place(x=305, y=60)

        self.ListBox2 = tk.Listbox(self.root, height=8, width=67, font=('Roboto', 10), bd=2, relief='groove')
        test_descriptions = [
            "1. Power Up Test #1 ",
            "2. Power Up Test #2",
            "3. Power Up Test #3",
            "4. Power Up Test #4",
            "5. Power Up Test #5",
            "6. Test Push Button #1",
            "7. Test Push Button #2",
            "8. Test Push Button #3",
            "9. Test Push Button #4. Batteries must be discharged.",
            "10. Test Push Button #5. Batteries must be discharged.",
            "11. Battery Disconnect Using Test Push Button #1",
            "12. Battery Disconnect Using Test Push Button #2",
            "13. Battery Disconnect Using Test Push Button #3",
            "14. Battery Disconnect Using Test Push Button #4",
            "15. Battery Disconnect Using Test Push Button #5",
            "16. Battery Disconnect Using Test Push Button #6",
            "17. Continous charge -> intemitent charge -> Autonomy",
            "18. Deep Discharge Battery: Continous charge -> intemitent charge -> Autonomy",
            "19. Autonomy auto-test",
            "20. Red LED testing using test button (Not implemented in the LX)",
            "21. Battery Disconection using power switch #1",
            "22. Battery Disconection using power switch #2",
            "23. Battery Disconection using power switch #3",
            "24. Temperature Derating",
            "25. Heater Testing",
            "26. Motion And Light Sensor (Not implemented in the LX)",
            "27. All Power Up Tests",
            "28. All Test Push Button",
            "29. All Battery Disconnect Using Test Push Button Tests",
            "30. All Battery Disconection using power switch",
            "31. All Battery Autonomy Tests"
        ]
        for i, description in enumerate(test_descriptions, start=1):
            self.ListBox2.insert(i, f"   {description}")
        self.ListBox2.place(x=320, y=90)

        self.RunButton = ttk.Button(self.root, text="Run Selected Test", command=self.run_chosen_test, style="Custom.TButton")
        self.RunButton.place(x=340, y=240, width=220, height=40)

        self.RunAllButton = ttk.Button(self.root, text="Run All Tests", command=self.run_all_tests, style="Custom.TButton")
        self.RunAllButton.place(x=570, y=240, width=220, height=40)

        # Results Frame
        self.frame3 = ttk.Frame(self.root, width=790, height=260, style="Custom.TFrame")
        self.frame3.place(x=30, y=320)

        self.Resultados = tk.Text(self.root, height=13, width=109, font=('Roboto', 10), bg='#e0e0e0', fg='#222222', bd=2, relief='sunken')
        self.Resultados.place(x=40, y=350)

        self.text4 = ttk.Label(self.root, text="RESULTS", font=('Roboto Bk', 12, 'bold'), style="Custom.TLabel")
        self.text4.place(x=40, y=324)

        # Vincular el evento de cierre de ventana a la función on_closing
        #self.protocol("WM_DELETE_WINDOW", self.on_closing)

        #self.ser = None

    def connect_microcontroller(self):
        selected_port = self.ListBox1.get(self.ListBox1.curselection())
        baud_rate = self.baud_rate.get()

        if selected_port and baud_rate:
            self.ser = serial.Serial(selected_port, baud_rate, timeout=1)
            time.sleep(2)  # Esperar a que el PIC se reinicie
            self.Resultados.insert(tk.END, f"Conectado a {selected_port} a {baud_rate} baudios\n")
        else:
            messagebox.showerror("Error de Conexión", "Seleccione un puerto COM y una tasa de baudios.")
        #self.is_connected = True


    def run_chosen_test(self):
        selected_function_index = self.ListBox2.curselection()
        global fecha_hora_inic 
        fecha_hora_inic= datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        

        if not selected_function_index:
            messagebox.showerror("Error de Selección", "Seleccione un test para ejecutar.")
            return

        selected_function = selected_function_index[0] + 1
        global gTempDerr
        global gContCharge
        global gDeepDischarge
        global gAllBatTests
        if selected_function == 24:
            gTempDerr = 1
            gContCharge = 0
            gDeepDischarge = 0
        elif selected_function == 17:
            gContCharge = 1
            gDeepDischarge = 0
            gTempDerr = 0
        elif  selected_function == 18:
            gDeepDischarge = 1
            gContCharge = 0
            gTempDerr = 0
        elif  selected_function == 31:
            gAllBatTests = 1
            gDeepDischarge = 0
            gContCharge = 0
            gTempDerr = 0
        else :
            gTempDerr = 0
            gContCharge = 0
            gDeepDischarge = 0
        self.ser.write(bytes([selected_function]))
        self.Resultados.insert(tk.END, f"Ejecutando test: {lista2[selected_function]}\n")
        while True:
            self.Resultados.update()  # mantener la interfaz gráfica respondiendo
            if self.ser.in_waiting > 0:
                try:
                    if gTempDerr == 1:
                        response = self.ser.read(38)
                        self.Resultados.insert(tk.END, f"Datos recibidos: {len(response)}\n")
                        if len(response) < 38:
                            messagebox.showerror("Error", f"No se recibieron todos los datos del PIC, solo se recibieron {len(response)}")
                            return
                    elif gContCharge == 1:
                        response = self.ser.read(254)
                        if len(response) < 254:
                            messagebox.showerror("Error",  f"No se recibieron todos los datos del PIC, solo se recibieron {len(response)}")
                            return
                    elif gDeepDischarge == 1:
                        response = self.ser.read(420)
                        if len(response) < 220:
                            messagebox.showerror("Error", f"No se recibieron todos los datos del PIC, solo se recibieron {len(response)}")
                            return
                    elif gAllBatTests == 1:
                        response = self.ser.read(640)
                        if len(response) < 640:
                            messagebox.showerror("Error", f"No se recibieron todos los datos del PIC, solo se recibieron {len(response)}")
                            return
                    else:
                        response = self.ser.read(34)
                        if len(response) < 34:
                            messagebox.showerror(f"No se recibieron todos los datos del PIC, solo se recibieron {len(response)}")
                            return
                    self.process_response(response)
                    return  # Salir del bucle y volver al inicio del programa después de procesar la respuesta
                except Exception as e:
                    messagebox.showerror("Error de Comunicación", f"Se produjo un error: {e}")
                    return
            time.sleep(0.1)  # Pequeña pausa para evitar que el bucle consuma demasiado CPU

        

    def run_all_tests(self):
        global gAllTests
        gAllTests = 1;
        self.ser.write((32).to_bytes(1, 'big'))
        self.Resultados.insert(tk.END, f"Ejecutando Todos los Tests. Duracion aproximada: 85 horas.\n")
        while True:
            self.Resultados.update()  # mantener la interfaz gráfica respondiendo
            if self.ser.in_waiting > 0:
                try:
                    response = self.ser.read(644)
                    if len(response) < 644:
                        messagebox.showerror("Error", f"No se recibieron todos los datos del PIC. solo se recibieron {len(response)}")
                        return
                    self.process_response(response)
                    return
                except Exception as e:
                    messagebox.showerror("Error de Comunicación", f"Se produjo un error: {e}")
                    return
            time.sleep(0.1)  # Pequeña pausa para evitar que el bucle consuma demasiado CPU
        
    #def on_closing(self):
        # Check if the microcontroller is connected
        #if self.is_connected:
            # Disconnect from the microcontroller if connected
            #self.disconnect_microcontroller()

        # Destroy the main window to close the GUI
        self.destroy()

    #def disconnect_microcontroller(self):
        #if self.ser:  # Check if serial object exists
            #self.ser.close()  # Close the serial port
            #self.is_connected = False

    def process_response(self, response):
        global gTempDerr
        global gContCharge
        global gDeepDischarge
        global gAllTests
        VPowSource = response[0]
        VDCBus = response[1]
        Test_OK = response[2]
        Test_ERROR = response[3]
        ErrorCodes = [int(response[i]) for i in range(4, 34)]
        Temp =[0, 0, 0, 0] 
        if gAllTests == 1:
            Temp =[int(response[i]) for i in range(34, 38)] 
            DatosGrafica24h_ = [int(response[i]) for i in range(38, 258)]
            DatosGrafica24h = Combine_bytes(DatosGrafica24h_)
            DatosGraficaCarga_ = [int(response[i]) for i in range(258, 404)]
            DatosGraficaCarga = Combine_bytes(DatosGraficaCarga_)
            DatosGraficaDescarga_ = [int(response[i]) for i in range(404, 644)]
            DatosGraficaDescarga = Combine_bytes(DatosGraficaDescarga_)
            gContCharge = 1
            gDeepDischarge = 1
            gTempDerr = 1
        elif gAllBatTests == 1:
            DatosGrafica24h_ = [int(response[i]) for i in range(34, 254)]
            DatosGrafica24h = Combine_bytes(DatosGrafica24h_)
            DatosGraficaCarga_ = [int(response[i]) for i in range(254, 400)]
            DatosGraficaCarga = Combine_bytes(DatosGraficaCarga_)
            DatosGraficaDescarga_ = [int(response[i]) for i in range(400, 640)]
            DatosGraficaDescarga = Combine_bytes(DatosGraficaDescarga_)
            gContCharge = 1
            gDeepDischarge = 1
        elif gTempDerr == 1:
            Temp = [int(response[i]) for i in range(34, 38)] 
        elif gContCharge == 1:
            DatosGrafica24h_ = [int(response[i]) for i in range(34, 254)]
            DatosGrafica24h = Combine_bytes(DatosGrafica24h_)
        elif gDeepDischarge == 1:
            DatosGraficaCarga_ = [int(response[i]) for i in range(34, 180)]
            DatosGraficaCarga = Combine_bytes(DatosGraficaCarga_)
            DatosGraficaDescarga_ = [int(response[i]) for i in range(180, 420)]
            DatosGraficaDescarga = Combine_bytes(DatosGraficaDescarga_)
        self.Resultados.insert(tk.END, f"Tests exitosos: {Test_OK}\n")
        self.Resultados.insert(tk.END, f"Test errorneos: {Test_ERROR}\n")
        if Test_ERROR == 0 : self.Resultados.insert(tk.END, f"No se han detectado errores.\n")
        else: 
            self.Resultados.insert(tk.END, f"Errores detectados: {ErrorCodes}\n")
            if Test_ERROR != 0:
                    for num in ErrorCodes:
                        if num != 0 and num in frases: 
                            self.Resultados.insert(tk.END, f"{frases[num]}\n")
        ContCharge_ERROR = 0;
        DeepDis_ERROR = 0;
        for num in ErrorCodes:
            if num > 169 & num<180:
                ContCharge_ERROR = 1;
            if num > 179 & num<190:
                DeepDis_ERROR = 1;
        if gContCharge == 1 and ContCharge_ERROR != 1 :
            self.create_graph24h( DatosGrafica24h, 10)
        if gDeepDischarge == 1 and DeepDis_ERROR != 1:
            self.create_graphC( DatosGraficaCarga, 15)
            self.create_graphD( DatosGraficaDescarga, 1)  
        self.create_report(Test_OK, Test_ERROR, ErrorCodes, Temp, VPowSource, VDCBus )
        return

    def create_graph24h(self, Datos, tiempo_muestreo):
        time_points = np.arange(0, len(Datos) * tiempo_muestreo, tiempo_muestreo)

        plt.figure(figsize=(8, 6))
        plt.plot(time_points, Datos, marker='.', linestyle='-', color='b')
        plt.title('Carga de las baterias en 24h:')
        plt.xlabel('Tiempo (min)')
        plt.ylabel('Tension de la bateria (mV)')
        plt.grid(True)
        plt.savefig('Grafica24h.png')
    
    def create_graphC(self, Datos, tiempo_muestreo):
        time_points = np.arange(0, len(Datos) * tiempo_muestreo, tiempo_muestreo)

        plt.figure(figsize=(8, 6))
        plt.plot(time_points, Datos, marker='o', linestyle='-', color='b')
        plt.title('Carga de las baterias:')
        plt.xlabel('Tiempo (min)')
        plt.ylabel('Tension de la bateria (mV)')
        plt.grid(True)
        plt.savefig('GraficaCarga.png')

    def create_graphD(self, Datos, tiempo_muestreo):
        time_points = np.arange(0, len(Datos) * tiempo_muestreo, tiempo_muestreo)

        plt.figure(figsize=(8, 6))
        plt.plot(time_points, Datos, marker='o', linestyle='-', color='b')
        plt.title('Descarga de las baterias:')
        plt.xlabel('Tiempo (min)')
        plt.ylabel('Tension de la bateria (mV)')
        plt.grid(True)
        plt.savefig('GraficaDescarga.png')

    def create_report(self, Test_OK, Test_ERROR, ErrorCodes, Temp, VPowSource, VDCBus):
        global gTempDerr
        global gContCharge
        global gDeepDischarge
        global fecha_hora_inic
        frases = {1: "Error de prueba 1", 2: "Error de prueba 2"}  # Ejemplo de frases de error

        # Crear el PDF
        pdf = PDFReport()
        pdf.add_page()
        
        # Agregar fecha y hora al documento
        pdf.chapter_body(f"Fecha y hora de inicio de los tests: {fecha_hora_inic}")
        fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        pdf.chapter_body(f"Fecha y hora de fin de los tests: {fecha_hora}")

        # Mostrar variables
        pdf.chapter_body(f"Tensión de la fuente de alimentación: {VPowSource}V. {'Tensión Correcta' if VPowSource >= 23 else 'Tensión Incorrecta'}")
        pdf.chapter_body(f"Tensión del bus DC: {VDCBus}V. {'Tensión Correcta' if VDCBus >= 23 else 'Tensión Incorrecta'}")

        pdf.chapter_body(f"Tests Exitosos: {Test_OK}")
        pdf.chapter_body(f"Tests Fallidos: {Test_ERROR}")

        if Test_ERROR != 0:
            pdf.chapter_body("Errores:")
            for num in ErrorCodes:
                if num != 0 and num in frases:
                    pdf.chapter_body_T(frases[num])
        else:
            pdf.chapter_body("No se han detectado errores")

        if gTempDerr == 1:
            pdf.chapter_body("Medidas de Corriente Obtenidas a Diferentes temperaturas:")
            pdf.chapter_body_T(f"A {Temp[0]}ºC la corriente de los LEDs es {Temp[1]} mA")
            pdf.chapter_body_T(f"A {Temp[2]}ºC la corriente de los LEDs es {Temp[3]} mA")

        y = pdf.get_y()

        if gContCharge == 1:
            pdf.chapter_body("Resultados del test de carga continua:")
            y = pdf.check_page_break(y + 10)
            pdf.add_image("Grafica24h.png", y)
            y = pdf.check_page_break(y + 110)  # Ajusta y según el tamaño de la imagen
        
        if gDeepDischarge == 1:
            pdf.add_page()
            y = 0
            pdf.chapter_body("Resultados del test de descarga completa:")
            y = pdf.check_page_break(y)
            pdf.add_image("GraficaCarga.png", y+50)
            y = pdf.check_page_break(y + 110)  # Ajusta y según el tamaño de la imagen
            pdf.add_image("GraficaDescarga.png", y+50)
            y = pdf.check_page_break(y + 110)  # Ajusta y según el tamaño de la imagen

        # Obtener el directorio del archivo .py actual
        script_directory = os.path.dirname(os.path.abspath(__file__))
        # Construir la ruta completa al archivo PDF
        fecha = datetime.now().strftime("%Y%m%d_%HH%M")
        output_file = os.path.join(script_directory, f"reporte_{fecha}.pdf")

        # Guardar el PDF en el directorio del archivo .py
        pdf.output(output_file)
        self.Resultados.insert(tk.END, f"Reporte PDF generado y guardado en {output_file}\n")
        return

def  Combine_bytes(byte_array):
        combined_array = []
        
        for i in range(0, len(byte_array), 2):
            high_byte = byte_array[i]
            low_byte = byte_array[i + 1]
            
            combined_value = (high_byte << 8) | low_byte 
            combined_array.append(combined_value)
        
        return combined_array

class PDFReport(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 16)
        self.cell(0, 10, 'IED Greenpower', 0, 1, 'C')  # Centrado
        self.set_font('Helvetica', 'B', 12)
        self.cell(0, 10, 'LX Firmware Tester Report:', 0, 1, 'C')  # Centrado
        self.ln(10)

    def chapter_title(self, title):
        self.set_font('Helvetica', 'B', 12)
        self.cell(0, 10, title, 0, 1, 'C')  # Centrado
        self.ln(3)

    def chapter_body(self, body):
        self.set_font('Helvetica', '', 12)
        self.multi_cell(0, 5, body)
        self.ln(2)

    def chapter_body_T(self, body):
        self.set_left_margin(20)
        self.set_font('Helvetica', '', 12)
        self.multi_cell(0, 5, body)
        self.ln(2)
        self.set_left_margin(10)

    def add_image(self, image_path, y):
        self.image(image_path, x=(210-150)/2, y=y, w=150, h=100)

    def check_page_break(self, y_position):
        if y_position > 250:  # Ajusta este valor según sea necesario
            self.add_page()
            return 10  # Reinicia la posición y
        return y_position


 

if __name__ == "__main__":
    root = tk.Tk()
    # Define styles
    style = ttk.Style()
    style.configure("Custom.TFrame", background="#c0c0c0")  # slightly darker grey
    style.configure("Custom.TLabel", background="#c0c0c0", foreground="#222222", font=('Roboto Bk', 12, 'bold'))
    style.configure("Custom.TButton", background="#444444", foreground="black", font=('Roboto Bk', 10), padding=5)
    style.configure("Custom.TRadiobutton", background="#c0c0c0", foreground="#222222", font=('Roboto', 10))

    app = UARTApp(root)
    root.mainloop()
