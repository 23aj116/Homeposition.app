import tkinter as tk
from tkinter import messagebox
from tkinter import font as tkfont

class Ui:
    def __init__(self, typing):
        self.typing = typing
        self.window = tk.Tk()
        self.window.title("タイピングゲーム")
        self.window.config(padx=20, pady=20, bg="#F0F0F0")
        self.window.geometry("600x400")  # ウィンドウサイズを設定

        # フォントの設定
        self.title_font = tkfont.Font(family="Helvetica", size=16, weight="bold")
        self.normal_font = tkfont.Font(family="Helvetica", size=12)
        self.large_font = tkfont.Font(family="Helvetica", size=14)

        # フレームの作成
        self.header_frame = tk.Frame(self.window, bg="#F0F0F0")
        self.header_frame.pack(fill=tk.X, pady=(0, 20))

        self.content_frame = tk.Frame(self.window, bg="#F0F0F0")
        self.content_frame.pack(expand=True, fill=tk.BOTH)

        # ヘッダー部分（スコア、タイマー）
        self.time_label = tk.Label(self.header_frame, text="60", font=self.title_font, bg="#F0F0F0", fg="#333333")
        self.time_label.pack(side=tk.LEFT, padx=(0, 20))

        self.score_label = tk.Label(self.header_frame, text=f"スコア: {self.typing.score}", font=self.normal_font, bg="#F0F0F0", fg="#333333")
        self.score_label.pack(side=tk.LEFT, padx=(0, 20))

        self.high_score = self.load_high_score()
        self.high_score_label = tk.Label(self.header_frame, text=f"ハイスコア: {self.high_score}", font=self.normal_font, bg="#F0F0F0", fg="#333333")
        self.high_score_label.pack(side=tk.LEFT)

        # 問題表示部分
        self.question_jpn_label = tk.Label(self.content_frame, text="", font=self.large_font, bg="#F0F0F0", fg="#333333")
        self.question_jpn_label.pack(pady=(0, 10))

        self.question_romaji_label = tk.Label(self.content_frame, text="", font=self.normal_font, bg="#F0F0F0", fg="#666666")
        self.question_romaji_label.pack(pady=(0, 20))

        # 入力欄
        self.type_entry = tk.Entry(self.content_frame, width=40, font=self.normal_font)
        self.type_entry.pack(pady=(0, 20))
        self.type_entry.bind("<KeyRelease>", self.keypress)

        # スタートボタン
        self.start_button = tk.Button(self.content_frame, text="ゲーム開始", command=self.start_game, font=self.normal_font, bg="#4CAF50", fg="white", activebackground="#45a049")
        self.start_button.pack()

        self.next_question_view()
        self.window.mainloop()

    def load_high_score(self):
        try:
            with open("Day82~Portfolio/Day85_typing_game/score.txt", mode="r") as file:
                return int(file.read().strip() or 0)
        except (FileNotFoundError, ValueError):
            return 0

    def start_game(self):
        self.start_button.pack_forget()  # スタートボタンを隠す
        self.type_entry.focus_set()
        self.count_down()
        # ここでゲーム開始のロジックを実装

    def next_question_view(self):
        self.current_quesiton=self.typing.next_question()
        self.question_jpn_label.config(text=self.current_quesiton["question"])
        
    def keypress(self,e):
        entry=self.type_entry.get()
        self.feedback(self.typing.check_answer(entry))
    
    def feedback(self,is_result):
        if is_result: #回答と入力が一致した場合は次の問題へ進む
            self.score_label.config(text=f"スコア:{self.typing.score}")
            self.next_question_view()
            self.type_entry.delete(0,tk.END)

    def count_down(self):
        if self.typing.time<0:
            self.typing.update_score(self.high_score)
            messagebox.showinfo("メッセージ", f"ゲーム終了です。スコアは {self.typing.score} です。")
            self.window.destroy()
            return
        
        self.time_label.config(text=self.typing.time)
        self.timer=self.window.after(1000,self.count_down)
        self.typing.time-=1 