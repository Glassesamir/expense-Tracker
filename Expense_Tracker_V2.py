
import customtkinter as ctk, json, os
F="expenses.json"; ctk.set_appearance_mode("dark"); ctk.set_default_color_theme("blue")
class App(ctk.CTk):
    def __init__(s):
        super().__init__(); s.title("Expense Tracker"); s.geometry("860x600")
        s.d=json.load(open(F,encoding="utf8")) if os.path.exists(F) else []
        ctk.CTkLabel(s,text="💰 Expense Tracker",font=("Segoe UI",24,"bold")).pack(pady=8)
        t=ctk.CTkFrame(s); t.pack(fill="x",padx=10)
        s.n=ctk.CTkEntry(t,placeholder_text="عنوان"); s.n.pack(side="left",padx=4,pady=8,expand=1,fill="x")
        s.a=ctk.CTkEntry(t,placeholder_text="مبلغ",width=110); s.a.pack(side="left",padx=4)
        s.k=ctk.CTkOptionMenu(t,values=["درآمد","هزینه"]); s.k.pack(side="left",padx=4)
        ctk.CTkButton(t,text="➕",width=45,command=s.add).pack(side="left")
        s.q=ctk.CTkEntry(t,placeholder_text="جستجو",width=160); s.q.pack(side="right",padx=4); s.q.bind("<KeyRelease>",lambda e:s.show())
        s.info=ctk.CTkLabel(s,text=""); s.info.pack()
        s.box=ctk.CTkScrollableFrame(s); s.box.pack(fill="both",expand=1,padx=10,pady=8)
        b=ctk.CTkFrame(s); b.pack(fill="x",padx=10,pady=5)
        ctk.CTkButton(b,text="حذف تیک‌خورده",command=s.clean).pack(side="left")
        ctk.CTkButton(b,text="حذف همه",fg_color="firebrick",command=s.clear).pack(side="right")
        s.show()
    def save(s): json.dump(s.d,open(F,"w",encoding="utf8"),ensure_ascii=False,indent=2)
    def add(s):
        try:v=float(s.a.get())
        except:return
        if not s.n.get().strip():return
        s.d.append({"t":s.n.get(),"v":v,"k":s.k.get(),"c":0}); s.n.delete(0,"end"); s.a.delete(0,"end"); s.save(); s.show()
    def show(s):
        [w.destroy() for w in s.box.winfo_children()]
        inc=sum(i["v"] for i in s.d if i["k"]=="درآمد"); exp=sum(i["v"] for i in s.d if i["k"]=="هزینه")
        s.info.configure(text=f"درآمد:{inc:,.0f} | هزینه:{exp:,.0f} | موجودی:{inc-exp:,.0f}")
        q=s.q.get().lower()
        for i,x in enumerate(s.d):
            if q and q not in x["t"].lower():continue
            f=ctk.CTkFrame(s.box); f.pack(fill="x",pady=3)
            v=ctk.BooleanVar(value=x["c"])
            c=ctk.CTkCheckBox(f,text=f'{x["t"]} | {x["k"]} | {x["v"]:,.0f}',variable=v,command=lambda n=i:s.tick(n)); c.pack(side="left",padx=6,pady=6)
            if x["c"]: c.select()
            ctk.CTkButton(f,text="✏",width=35,command=lambda n=i:s.edit(n)).pack(side="right",padx=2)
            ctk.CTkButton(f,text="🗑",width=35,command=lambda n=i:s.del1(n)).pack(side="right")
    def tick(s,i): s.d[i]["c"]^=1; s.save(); s.show()
    def del1(s,i): s.d.pop(i); s.save(); s.show()
    def edit(s,i):
        w=ctk.CTkInputDialog(text="عنوان جدید",title="ویرایش"); t=w.get_input()
        if t: s.d[i]["t"]=t; s.save(); s.show()
    def clean(s): s.d=[i for i in s.d if not i["c"]]; s.save(); s.show()
    def clear(s): s.d=[]; s.save(); s.show()
App().mainloop()
