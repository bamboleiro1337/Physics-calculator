import customtkinter as ctk
import p22
import p88
import p121
import p160
import p259
import p323
import p623
import p812
import p920
import p950
import p1027
import p1032
import p1140
import p1182
import p1247
import p4184
import p4224
import p8122

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Problems Calculator")
        self.geometry("800x500")
        self.iconbitmap("tntubest.ico")
        self.navbar_scroll = ctk.CTkScrollableFrame(self, width=200, orientation="vertical")
        self.navbar_scroll.pack(side="left", fill="y")
        
        self.main_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.main_frame.pack(side="left", fill="both", expand=True)

        self.pages = {}


        self.footer_label = ctk.CTkLabel(
            self,
            text="© Copyright 2025 Oleg Kuchkuda — Problems Calculator | Telegram: @cyberccmber",
            font=("Arial", 11),
            text_color="gray"
        )
        self.footer_label.place(relx=0.55, rely=0.99, anchor="s")

        self.problem_list = {
            "2.2": p22.create_page,
            "8.8": p88.create_page,
            "1.21": p121.create_page,
            "1.60": p160.create_page,
            "2.59": p259.create_page,
            "3.23": p323.create_page,
            "6.23": p623.create_page,
            "8.12": p812.create_page,
            "9.20": p920.create_page,
            "9.50": p950.create_page,
            "10.27": p1027.create_page,
            "10.32": p1032.create_page,
            "11.40": p1140.create_page,
            "1.182": p1182.create_page,
            "1.247": p1247.create_page,
            "4.184": p4184.create_page,
            "8.122": p8122.create_page,
            "4.224": p4224.create_page,
        }

        self.create_buttons()


    def create_buttons(self):
        for name, create_func in self.problem_list.items():
            page = create_func(self.main_frame)
            page.place(relwidth=1, relheight=1)
            self.pages[name] = page

            btn = ctk.CTkButton(
                self.navbar_scroll,
                text=name,
                width=170,
                height=50,
                font=("Arial", 16),
                command=lambda n=name: self.show_page(n)
            )
            btn.pack(side="top", padx=5, pady=5, fill="x")


        self.show_page(list(self.problem_list.keys())[0])


    def show_page(self, name):
        self.pages[name].tkraise()



app = App()
app.mainloop()
