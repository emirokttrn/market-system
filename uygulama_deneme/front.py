import tkinter as tk
from tkinter import messagebox
from back import PRODUCT, Inventory, employeer, manager

inventory = Inventory()

def add_product_gui():
    name = entry_name.get().strip()
    price_text = entry_price.get().strip()
    code = entry_code.get().strip()
    category = entry_category.get().strip()

    if not name or not price_text or not code or not category:
        messagebox.showerror("Hata", "Tüm ürün alanlarını doldurmalısın.")
        return

    try:
        price = float(price_text)
    except ValueError:
        messagebox.showerror("Hata", "Fiyat sayı olmalı.")
        return

    product = PRODUCT(name, price, code, category)
    inventory.add_product(product)
    messagebox.showinfo("Başarılı", f"{name} ürünü envantere eklendi.")
    clear_product_entries()
    show_inventory_gui()


def delete_product_gui():
    code = entry_delete_code.get().strip()
    if not code:
        messagebox.showerror("Hata", "Silmek için ürün kodu gir.")
        return

    # Basit bir kontrol: listede var mı?
    found = False
    for p in inventory.inventory:
        if p.product_code == code:
            found = True
            break

    if not found:
        messagebox.showwarning("Uyarı", "Bu koda sahip ürün bulunamadı.")
        return

    inventory.delete_product(code)
    messagebox.showinfo("Başarılı", f"{code} kodlu ürün silindi.")
    entry_delete_code.delete(0, tk.END)
    show_inventory_gui()


def show_inventory_gui():
    text_inventory.delete("1.0", tk.END)
    if not inventory.inventory:
        text_inventory.insert(tk.END, "Envanter boş.\n")
        return

    for p in inventory.inventory:
        text_inventory.insert(tk.END, p.show_product() + "\n")


def clear_product_entries():
    entry_name.delete(0, tk.END)
    entry_price.delete(0, tk.END)
    entry_code.delete(0, tk.END)
    entry_category.delete(0, tk.END)

# ------------------ ÇALIŞAN / YÖNETİCİ MAAŞ HESABI ------------------ #

def calculate_employee_salary_gui():
    name = emp_name.get().strip()
    surname = emp_surname.get().strip()
    address = emp_address.get().strip()
    position = emp_position.get().strip()
    salary_text = emp_salary.get().strip()
    work_time_text = emp_work_time.get().strip()

    if not (name and surname and address and position and salary_text and work_time_text):
        messagebox.showerror("Hata", "Tüm alanları doldurmalısın.")
        return

    try:
        salary = float(salary_text)
    except ValueError:
        messagebox.showerror("Hata", "Maaş sayı olmalı.")
        return

    try:
        # Örn: "9,10,7,11" -> [9,10,7,11]
        work_time_list = [int(x.strip()) for x in work_time_text.split(",") if x.strip()]
    except ValueError:
        messagebox.showerror("Hata", "Çalışma saatlerini virgülle ayrılmış sayılar olarak gir. Örn: 9,10,7,11")
        return

    emp = employeer(name, surname, address, position, salary, work_time_list)
    emp.calculate_salary()
    label_emp_result.config(text=f"Yeni maaş (employee): {emp.new_salary}")


def calculate_manager_salary_gui():
    name = man_name.get().strip()
    surname = man_surname.get().strip()
    address = man_address.get().strip()
    position = man_position.get().strip()
    salary_text = man_salary.get().strip()
    work_time_text = man_work_time.get().strip()

    if not (name and surname and address and position and salary_text and work_time_text):
        messagebox.showerror("Hata", "Tüm alanları doldurmalısın.")
        return

    try:
        salary = float(salary_text)
    except ValueError:
        messagebox.showerror("Hata", "Maaş sayı olmalı.")
        return

    try:
        work_time_list = [int(x.strip()) for x in work_time_text.split(",") if x.strip()]
    except ValueError:
        messagebox.showerror("Hata", "Çalışma saatlerini virgülle ayrılmış sayılar olarak gir. Örn: 9,10,7,11")
        return

    man = manager(name, surname, address, position, salary, work_time_list)
    man.calculate_salary()
    label_man_result.config(text=f"Yeni maaş (manager): {man.new_salary}")

root = tk.Tk()
root.title("Market Sistemi - Tkinter Front")

# Ana pencereyi iki parçaya bölelim: sol ürün, sağ çalışan
frame_left = tk.Frame(root, padx=10, pady=10)
frame_left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

frame_right = tk.Frame(root, padx=10, pady=10)
frame_right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

# --------- SOL TARAF: ÜRÜN / ENVANTER --------- #
label_title = tk.Label(frame_left, text="Ürün İşlemleri", font=("Arial", 14, "bold"))
label_title.grid(row=0, column=0, columnspan=2, pady=5)

# Ürün adı
tk.Label(frame_left, text="Ürün Adı:").grid(row=1, column=0, sticky="e")
entry_name = tk.Entry(frame_left, width=25)
entry_name.grid(row=1, column=1)

# Ürün fiyatı
tk.Label(frame_left, text="Ürün Fiyatı:").grid(row=2, column=0, sticky="e")
entry_price = tk.Entry(frame_left, width=25)
entry_price.grid(row=2, column=1)

# Ürün kodu
tk.Label(frame_left, text="Ürün Kodu:").grid(row=3, column=0, sticky="e")
entry_code = tk.Entry(frame_left, width=25)
entry_code.grid(row=3, column=1)

# Ürün kategorisi
tk.Label(frame_left, text="Kategori:").grid(row=4, column=0, sticky="e")
entry_category = tk.Entry(frame_left, width=25)
entry_category.grid(row=4, column=1)

# Butonlar
btn_add = tk.Button(frame_left, text="Ürün Ekle", command=add_product_gui)
btn_add.grid(row=5, column=0, pady=5)

btn_show = tk.Button(frame_left, text="Envanteri Göster", command=show_inventory_gui)
btn_show.grid(row=5, column=1, pady=5)

# Silme alanı
tk.Label(frame_left, text="Silinecek Ürün Kodu:").grid(row=6, column=0, sticky="e")
entry_delete_code = tk.Entry(frame_left, width=25)
entry_delete_code.grid(row=6, column=1)

btn_delete = tk.Button(frame_left, text="Ürün Sil", command=delete_product_gui)
btn_delete.grid(row=7, column=0, columnspan=2, pady=5)

# Envanter gösterimi
tk.Label(frame_left, text="Envanter:").grid(row=8, column=0, columnspan=2, sticky="w")
text_inventory = tk.Text(frame_left, width=50, height=15)
text_inventory.grid(row=9, column=0, columnspan=2, pady=5)

# --------- SAĞ TARAF: ÇALIŞAN / MANAGER --------- #

label_emp_title = tk.Label(frame_right, text="Çalışan Maaş Hesabı", font=("Arial", 12, "bold"))
label_emp_title.grid(row=0, column=0, columnspan=2, pady=5)

tk.Label(frame_right, text="İsim:").grid(row=1, column=0, sticky="e")
emp_name = tk.Entry(frame_right, width=20)
emp_name.grid(row=1, column=1)

tk.Label(frame_right, text="Soyisim:").grid(row=2, column=0, sticky="e")
emp_surname = tk.Entry(frame_right, width=20)
emp_surname.grid(row=2, column=1)

tk.Label(frame_right, text="Adres:").grid(row=3, column=0, sticky="e")
emp_address = tk.Entry(frame_right, width=20)
emp_address.grid(row=3, column=1)

tk.Label(frame_right, text="Pozisyon:").grid(row=4, column=0, sticky="e")
emp_position = tk.Entry(frame_right, width=20)
emp_position.grid(row=4, column=1)

tk.Label(frame_right, text="Maaş:").grid(row=5, column=0, sticky="e")
emp_salary = tk.Entry(frame_right, width=20)
emp_salary.grid(row=5, column=1)

tk.Label(frame_right, text="Çalışma saatleri (virgüllü):").grid(row=6, column=0, sticky="e")
emp_work_time = tk.Entry(frame_right, width=20)
emp_work_time.grid(row=6, column=1)

btn_calc_emp = tk.Button(frame_right, text="Employee Maaş Hesapla", command=calculate_employee_salary_gui)
btn_calc_emp.grid(row=7, column=0, columnspan=2, pady=5)

label_emp_result = tk.Label(frame_right, text="Yeni maaş (employee): -")
label_emp_result.grid(row=8, column=0, columnspan=2, pady=5)

# Manager
label_man_title = tk.Label(frame_right, text="Manager Maaş Hesabı", font=("Arial", 12, "bold"))
label_man_title.grid(row=9, column=0, columnspan=2, pady=10)

tk.Label(frame_right, text="İsim:").grid(row=10, column=0, sticky="e")
man_name = tk.Entry(frame_right, width=20)
man_name.grid(row=10, column=1)

tk.Label(frame_right, text="Soyisim:").grid(row=11, column=0, sticky="e")
man_surname = tk.Entry(frame_right, width=20)
man_surname.grid(row=11, column=1)

tk.Label(frame_right, text="Adres:").grid(row=12, column=0, sticky="e")
man_address = tk.Entry(frame_right, width=20)
man_address.grid(row=12, column=1)

tk.Label(frame_right, text="Pozisyon:").grid(row=13, column=0, sticky="e")
man_position = tk.Entry(frame_right, width=20)
man_position.grid(row=13, column=1)

tk.Label(frame_right, text="Maaş:").grid(row=14, column=0, sticky="e")
man_salary = tk.Entry(frame_right, width=20)
man_salary.grid(row=14, column=1)

tk.Label(frame_right, text="Çalışma saatleri (virgüllü):").grid(row=15, column=0, sticky="e")
man_work_time = tk.Entry(frame_right, width=20)
man_work_time.grid(row=15, column=1)

btn_calc_man = tk.Button(frame_right, text="Manager Maaş Hesapla", command=calculate_manager_salary_gui)
btn_calc_man.grid(row=16, column=0, columnspan=2, pady=5)

label_man_result = tk.Label(frame_right, text="Yeni maaş (manager): -")
label_man_result.grid(row=17, column=0, columnspan=2, pady=5)

root.mainloop()