from tkinter import *

def calculate():
    data = float(entry1.get())
    data = 9.0/5.0*data+32.0
    entry2.insert(0, data)
    entry1.delete(0,END) #입력 창을 지운다
    # sock.send(str(temp).encode()) #send the temp in C to server

root = Tk()
message_label = Label(text='Enter a temperature(C)  ',font=('Verdana', 11))
entry1 = Entry(font=('Verdana', 16), width=5)

recv_label = Label(text='Temperature in F  ',font=('Verdana', 11))
entry2 = Entry(font=('Verdana', 16), width=5)

empty_label = Label(text = '', font=('Verdana', 5))

calc_button = Button(text='전송', font=('Verdana', 10), command=calculate)
message_label.grid(row=0, column=0, sticky=W)
recv_label.grid(row=1, column=0, sticky=W)
entry1.grid(row=0, column=1)
entry2.grid(row=1, column=1)
calc_button.grid(row=0, column=2, padx=10, pady=10)
empty_label.grid(row=2, column=0)

root.mainloop()
