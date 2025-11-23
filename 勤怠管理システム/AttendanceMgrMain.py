import tkinter
from tkinter import messagebox


class Application(tkinter.Frame):
    def __init__(self,root=None):
        super().__init__(root, width=380, height=280,
                         borderwidth=1, relief='groove')
        
        self.root = root
        self.pack()
        self.pack_propagate(0)
        self.create_widgets()

    def create_widgets(self):

        
        label_subtitle = tkinter.Label(self, text= "新規登録", font=("MSゴシック", "20", "bold"))
        label_subtitle.place( x= 10, y= 10 )

        label_1 = tkinter.Label(self, text= "雇用形態")
        label_1.place( x= 10, y= 50 )

        self.selected_radio = tkinter.StringVar()
        radio_1 = tkinter.Radiobutton(self, text="正社員", value='正社員', variable=self.selected_radio)
        radio_2 = tkinter.Radiobutton(self, text="契約社員", value='契約社員', variable=self.selected_radio)

        radio_1.place( x= 80, y= 50 )
        radio_2.place( x= 160, y= 50 )


        label_2 = tkinter.Label(self, text= "社員番号")
        label_2.place( x= 10, y= 80 )

        self.text_box_EmployeeID = tkinter.Entry(self, width=30)
        self.text_box_EmployeeID.place( x= 80, y= 80 )

        label_3 = tkinter.Label(self, text= "氏名")
        label_3.place( x= 10, y= 110 )

        self.text_box_EmployeeName = tkinter.Entry(self, width=30)
        self.text_box_EmployeeName.place( x= 80, y= 110 )

        button = tkinter.Button(self, text= '登録', command=self.submit)
        button.place( x= 80, y= 150 )




    def submit(self):


        EmploymentStatus = self.selected_radio.get()
        EmployeeID = self.text_box_EmployeeID.get()
        EmployeeName = self.text_box_EmployeeName.get()
        print(EmploymentStatus)
        print(EmployeeID)
        print(EmployeeName)

        messagebox.showinfo("確認", "登録しました。")

        self.selected_radio.set(0)
        self.text_box_EmployeeID.delete(0, tkinter.END)
        self.text_box_EmployeeName.delete(0, tkinter.END)


def main():

    root = tkinter.Tk()
    root.title("勤怠管理システム")
    root.geometry('400x300+0+0')

    app = Application(root=root)

    app.mainloop()


if __name__ == "__main__":
    main()
