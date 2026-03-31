########### KIEM TRA GIUA KY
########### PHAM VO MAI XUAN
########### CHU DE: GAMES DEVELOPMENT
import tkinter as tk
import random
from PIL import Image, ImageTk
import os
import pygame
from tkinter import ttk
from tkinter import messagebox
import mysql.connector

class XiDzach:
    def __init__(self, win):
        self.win = win
        win.title("PhamVoMaiXuan")
        win.configure(bg='darkgreen') 
        win.iconbitmap('fulldeck/card.ico')

        self.card_images = self.load_card_images()
        self.deck = self.create_deck()
        self.nguoi_choi = []
        self.chu_ban = []

        self.notebook = ttk.Notebook(win)
        self.notebook.pack(expand=True, fill='both')

        # Tab 1
        self.tab1 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab1, text="Chơi Game")

        self.game_frame = tk.LabelFrame(self.tab1, text="Khu vực chơi", bg='darkgreen', fg='white')
        self.game_frame.pack(pady=10, padx=10, fill='both', expand=True)

        self.label = tk.Label(self.game_frame, text="Chào mừng đến với Xì Dzách!", bg='darkgreen', fg='white', font=("Arial", 16))
        self.label.pack(pady=10)

        self.dealer_frame = tk.Frame(self.game_frame, bg='darkgreen')
        self.dealer_frame.pack(pady=5)
        self.dealer_label = tk.Label(self.dealer_frame, text="Chủ bàn: ", bg='darkgreen', fg='white')
        self.dealer_label.pack()

        self.player_frame = tk.Frame(self.game_frame, bg='darkgreen')
        self.player_frame.pack(pady=5)
        self.player_label = tk.Label(self.player_frame, text="Bài của bạn: ", bg='darkgreen', fg='white')
        self.player_label.pack()

        ################# Combobox
        self.bg_options = ["darkgreen", "darkblue", "brown", "black"]
        self.bg_var = tk.StringVar(value=self.bg_options[0])
        self.bg_combobox = ttk.Combobox(self.game_frame, textvariable=self.bg_var, values=self.bg_options, state="readonly")
        self.bg_combobox.bind("<<ComboboxSelected>>", self.change_background)
        self.bg_combobox.pack(pady=10, padx=10, anchor='ne')

        ################### label frame for actions
        self.button_frame = tk.LabelFrame(self.game_frame, text="Hành động", bg='darkgreen', fg='white')
        self.button_frame.pack(pady=5, padx=10)

        self.rut_button = tk.Button(self.button_frame, text="Rút bài", command=self.rut, bg='lightblue')
        self.rut_button.pack(side=tk.LEFT, padx=5)

        self.dung_button = tk.Button(self.button_frame, text="Dừng", command=self.dung, bg='lightblue')
        self.dung_button.pack(side=tk.LEFT, padx=5)

        self.reset_button = tk.Button(self.button_frame, text="Ván mới", command=self.van_moi, bg='lightblue')
        self.reset_button.pack(side=tk.LEFT, padx=5)

        self.result_label = tk.Label(self.game_frame, text="", bg='darkgreen', fg='white')
        self.result_label.pack(pady=10)

        pygame.mixer.init()
        self.rut_sound = pygame.mixer.Sound("sounds/rutbai.mp3")
        self.reset_sound = pygame.mixer.Sound("sounds/xaobai.mp3")
        self.ok_sound = pygame.mixer.Sound("sounds/check.mp3")
        self.lose_sound = pygame.mixer.Sound("sounds/lose.mp3")
        self.win_sound = pygame.mixer.Sound("sounds/win.mp3")

        self.van_moi()

        # Tab 2
        self.tab2 = ttk.Frame(self.notebook)
        self.notebook.add(self.tab2, text="Hướng dẫn")

        self.instructions_frame = tk.LabelFrame(self.tab2, text="Hướng dẫn chơi", bg='darkgreen', fg='white')
        self.instructions_frame.pack(pady=10, padx=10, fill='both', expand=True)

        self.info_button = tk.Button(self.instructions_frame, text="Cách chơi", command=self.show_info, bg='lightblue')
        self.info_button.pack(pady=20)

        self.set_background('darkgreen')  # Set initial background for both tabs
        ####### MySQL
        try:
            self.connection = mysql.connector.connect(
                host='127.0.0.1',
                user='root',
                password='123456',
            )
            self.cursor = self.connection.cursor()
            print("Database connection successful.")
        except mysql.connector.Error as err:
            print(f"Error: {err}")

    def show_info(self):
        messagebox.showinfo("Hướng dẫn", "Chào mừng bạn đến với trò chơi Xì Dzách!\nTrò chơi sử dụng bộ bài chuẩn 52 lá. Ban đầu, mỗi người sẽ được chia 2 lá bài, sau đó sẽ tùy ý bốc thêm bài. Người chơi sẽ cố gắng đạt được tổng điểm từ các lá bài càng gần hoặc bằng 21 điểm càng tốt, nhưng không được vượt quá 21 điểm.\nCách tính điểm như sau:\n+ Các lá bài: 2, 3, 4, 5, 6, 7, 8, 9, 10 thì số điển tương ứng với con số.\n+ Các lá bài: J, Q, K thì mỗi lá được tính 10 điểm.\n+ Lá bài át(A): Có thể tính linh hoạt là 1 điểm, 10 điểm hoặc 11 điểm.\nTổng điểm là điểm của tất cả các lá bài trên tay cộng lại.")

    def set_background(self, color):
        self.win.configure(bg=color)

        # Cập nhật màu nền cho các label frame trong tab 1
        self.game_frame.configure(bg=color)
        for widget in self.game_frame.winfo_children():
            if isinstance(widget, tk.Label):
                widget.configure(bg=color)
            elif isinstance(widget, tk.Frame):
                widget.configure(bg=color)
            elif isinstance(widget, ttk.Combobox):
                widget.configure(background=color)

        # Cập nhật màu nền cho các label frame trong tab 2
        self.instructions_frame.configure(bg=color)
        for widget in self.instructions_frame.winfo_children():
            if isinstance(widget, tk.Button):
                widget.configure(bg='lightblue')

    def change_background(self, event):
        selected_color = self.bg_var.get()
        self.set_background(selected_color)

    def load_card_images(self):
        card_images = {}
        card_folder = 'fulldeck'
        for filename in os.listdir(card_folder):
            if filename.endswith('.png'):
                card_name = filename[:-4]
                card_images[card_name] = ImageTk.PhotoImage(Image.open(os.path.join(card_folder, filename)))
        
        card_images['baiup'] = ImageTk.PhotoImage(Image.open(os.path.join(card_folder, 'baiup.png')))
        return card_images

    def create_deck(self):
        suits = ['C', 'R', 'CH', 'B']
        values = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        deck = [(value +"_"+ suit, suit) for suit in suits for value in values]
        random.shuffle(deck)
        return deck

    def deal_card(self):
        return self.deck.pop()

    def tinh_diem(self, hand):
        score = 0
        aces = 0

        for card, _ in hand:
            value = card.split('_')[0]
            if value in ['J', 'Q', 'K']:
                score += 10
            elif value == 'A':
                score += 11
                aces += 1
            else:
                score += int(value)

        while score > 21 and aces:
            score -= 10
            aces -= 1

        if len(hand) == 2 and aces == 2:
            return 21

        return score

    def update_display(self):
        self.update_hand_display(self.nguoi_choi, self.player_frame, "Bài của bạn: ")
        chu_ban_to_show = [('baiup', '')] * len(self.chu_ban)
        self.update_hand_display(chu_ban_to_show, self.dealer_frame, "Chủ bàn: ")

        self.diem_ng_choi_label = tk.Label(self.player_frame, text=f"Điểm: {self.tinh_diem(self.nguoi_choi)}", bg='darkgreen', fg='white')
        self.diem_ng_choi_label.pack()

    def update_hand_display(self, hand, frame, label_text):
        for widget in frame.winfo_children():
            widget.destroy()

        label = tk.Label(frame, text=label_text, bg='darkgreen', fg='white')
        label.pack()

        for card in hand:
            img_name = card[0]
            img = self.card_images[img_name]
            img_label = tk.Label(frame, image=img)
            img_label.image = img
            img_label.pack(side=tk.LEFT)

    def rut(self):
        diem_ng_choi = self.tinh_diem(self.nguoi_choi)

        if diem_ng_choi == 21 or (any(card[0] == 'A' for card in self.nguoi_choi) and any(card[0] in ['A','10'] for card in self.nguoi_choi)):
            self.result_label.config(text="Bạn đã có 21 điểm! Không thể rút thêm.")
            return

        self.nguoi_choi.append(self.deal_card())
        self.rut_sound.play()
        self.update_display()

        if self.tinh_diem(self.nguoi_choi) > 21:
            self.result_label.config(text="Bạn đã vượt quá 21 điểm. Bạn THUA")
            self.lose_sound.play()
            self.rut_button.config(state=tk.DISABLED)
            self.dung_button.config(state=tk.DISABLED)

        if len(self.nguoi_choi) == 5:
            self.result_label.config(text="Bạn đã rút đủ 5 lá bài!")
            self.rut_button.config(state=tk.DISABLED)

    def dung(self):
        diem_ng_choi = self.tinh_diem(self.nguoi_choi)

        if diem_ng_choi < 16:
            self.result_label.config(text="Bạn chưa đủ điểm để dừng! Hãy rút thêm để được ít nhất 16 điểm")
            return

        while len(self.chu_ban) < 5 and self.tinh_diem(self.chu_ban) < 15:
            self.chu_ban.append(self.deal_card())

        self.update_display_dealer_full()

        diem_chu_ban = self.tinh_diem(self.chu_ban)

        p_ngulinh = len(self.nguoi_choi) == 5 and diem_ng_choi <= 21
        c_ngulinh = len(self.chu_ban) == 5 and diem_chu_ban <= 21

        if p_ngulinh and c_ngulinh:
            self.result_label.config(text="Kết quả HÒA! Cả hai đều NGŨ LINH.")
            self.ok_sound.play()
        elif p_ngulinh:
            self.result_label.config(text="Bạn đã THẮNG! NGŨ LINH!")
            self.win_sound.play()
        elif c_ngulinh:
            self.result_label.config(text="Bạn đã THUA! Chủ bàn có NGŨ LINH")

        elif diem_ng_choi > 21 and diem_chu_ban > 21:
            self.result_label.config(text="Cả hai đều vượt quá 21 điểm. Kết quả HÒA")
        elif diem_ng_choi > 21:
            self.result_label.config(text="Bạn đã vượt quá 21 điểm. Bạn THUA")
            self.lose_sound.play()
        elif diem_chu_ban > 21:
            self.result_label.config(text="Chủ bàn đã vượt quá 21 điểm. Bạn THẮNG!")
            self.win_sound.play()
        elif diem_ng_choi == 21 and diem_chu_ban == 21 and len(self.chu_ban) < 3 and len(self.nguoi_choi) < 3:
            player_21_AA = any(card[0] == 'A' for card in self.nguoi_choi) and any(card[0] in ['A'] for card in self.nguoi_choi)
            dealer_21_AA = any(card[0] == 'A' for card in self.chu_ban) and any(card[0] in ['A'] for card in self.chu_ban)
            player_21_A_ = any(card[0] == 'A' for card in self.nguoi_choi) and any(card[0] in ['10', 'J', 'Q', 'K'] for card in self.nguoi_choi)
            dealer_21_A_ = any(card[0] == 'A' for card in self.chu_ban) and any(card[0] in ['10', 'J', 'Q', 'K'] for card in self.chu_ban)

            if player_21_AA and dealer_21_AA:
                self.result_label.config(text="Kết quả HÒA!")
                self.ok_sound.play()
            elif player_21_AA and dealer_21_A_:
                self.result_label.config(text="Bạn đã THẮNG!")
                self.win_sound.play()
            elif dealer_21_AA and player_21_A_:
                self.result_label.config(text="Bạn đã THUA!")
                self.lose_sound.play()
            elif player_21_AA:
                self.result_label.config(text="Bạn đã THẮNG!")
                self.win_sound.play()
            elif dealer_21_AA:
                self.result_label.config(text="Bạn đã THUA!")
                self.lose_sound.play()

            elif player_21_A_ and dealer_21_A_:
                self.result_label.config(text="Kết quả HÒA!")
                self.ok_sound.play()
            elif player_21_A_:
                self.result_label.config(text="Bạn đã THẮNG!")
                self.win_sound.play()
            elif dealer_21_A_:
                self.result_label.config(text="Bạn đã THUA!")
                self.lose_sound.play()

        else:
            if diem_ng_choi == diem_chu_ban:
                self.result_label.config(text="Kết quả HÒA")
                self.ok_sound.play()
            elif diem_ng_choi > diem_chu_ban:
                self.result_label.config(text="Bạn đã THẮNG!")
                self.win_sound.play()
            else:
                self.result_label.config(text="Bạn đã THUA!")
                self.lose_sound.play()

        self.rut_button.config(state=tk.DISABLED)
        self.dung_button.config(state=tk.DISABLED)

    def update_display_dealer_full(self):
        self.update_hand_display(self.chu_ban, self.dealer_frame, "Chủ bàn: ")
        diem_chu_ban = self.tinh_diem(self.chu_ban)
        self.diem_chu_ban_label = tk.Label(self.dealer_frame, text=f"Điểm: {diem_chu_ban}", bg='darkgreen', fg='white')
        self.diem_chu_ban_label.pack()

    def van_moi(self):
        self.deck = self.create_deck()
        self.nguoi_choi = [self.deal_card(), self.deal_card()]
        self.chu_ban = [self.deal_card(), self.deal_card()]
        self.result_label.config(text="")
        self.rut_button.config(state=tk.NORMAL)
        self.dung_button.config(state=tk.NORMAL)
        self.update_display()
        self.reset_sound.play()
    
    def save_score(self, player_name, score):
        try:
            query = "INSERT INTO scores (player_name, score) VALUES (%s, %s)"
            self.cursor.execute(query, (player_name, score))
            self.connection.commit()
        except mysql.connector.Error as err:
            print(f"Error: {err}")
    def __del__(self):
        if self.connection.is_connected():
            self.cursor.close()
            self.connection.close()
            print("Database connection closed.")
            self.save_score("Player Name", self.tinh_diem(self.nguoi_choi))

if __name__ == "__main__":
    root = tk.Tk()
    game = XiDzach(root)
    root.mainloop()

