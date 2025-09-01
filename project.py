from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Combobox, Style, Label as TtkLabel
import random
import os
import qrcode
from PIL import Image, ImageTk

root = Tk()
root.title("Animated Billing Software")
root.geometry('1280x720')
bg_color = '#4D0039'
accent_color = '#FFD700'
entry_bg = '#FFF0F5'
text_fg = '#000000'

# ====================== Variables ==================
c_name = StringVar()
c_phone = StringVar()
item = StringVar()
Rate = IntVar()
quantity = IntVar()
discount = IntVar()
bill_no = StringVar()
payment_method = StringVar()
x = random.randint(1000, 9999)
bill_no.set(str(x))

l = []

# ====================== Animation ==================
title_text = "Welcome to Laxmi Retail Billing Software"
def animate_title(pos=0):
    current = title_text[:pos]
    title.config(text=current)
    if pos < len(title_text):
        root.after(100, animate_title, pos + 1)
    else:
        root.after(2000, lambda: animate_title(0))  # Restart animation

# ====================== QR Code Function ==================
def generate_qr(amount):
    method = payment_method.get()

    if method == "UPI":
        upi_id = "ayushkapatel2611@oksbi"   # your GPay UPI ID
        pay_url = f"upi://pay?pa={upi_id}&pn=LaxmiRetail&am={amount}&cu=INR"
    else:
        messagebox.showinfo("Info", "QR code available only for UPI payment.")
        return

    # Generate QR code
    qr = qrcode.make(pay_url)
    qr.save("payment_qr.png")

    # Show QR in popup window
    qr_window = Toplevel(root)
    qr_window.title("UPI Payment QR")
    qr_window.geometry("320x420")

    qr_img = Image.open("payment_qr.png")
    qr_img = qr_img.resize((250, 250))
    qr_photo = ImageTk.PhotoImage(qr_img)

    Label(qr_window, text=f"Scan & Pay ₹{amount}", font=("Arial", 14)).pack(pady=10)
    qr_label = Label(qr_window, image=qr_photo)
    qr_label.image = qr_photo
    qr_label.pack()

    # Simulated payment confirmation button
    def simulate_payment():
        messagebox.showinfo("Payment Status", f"✅ Payment of ₹{amount} received successfully!")
        qr_window.destroy()  # Close QR window

    Button(qr_window, text="Payment Received", command=simulate_payment, bg="green", fg="white", font=("Arial", 12, "bold")).pack(pady=15)

# ====================== Simulated Payment for Card/NetBanking ==================
def simulate_payment_window(method, amount):
    pay_win = Toplevel(root)
    pay_win.title(f"{method} Payment")
    pay_win.geometry("350x300")

    Label(pay_win, text=f"{method} Payment - ₹{amount}", font=("Arial", 14, "bold")).pack(pady=15)

    if method in ["Credit Card", "Debit Card"]:
        Label(pay_win, text="Card Number:", font=("Arial", 12)).pack(pady=5)
        Entry(pay_win, width=25, font=("Arial", 12)).pack(pady=5)

        Label(pay_win, text="Expiry (MM/YY):", font=("Arial", 12)).pack(pady=5)
        Entry(pay_win, width=10, font=("Arial", 12)).pack(pady=5)

        Label(pay_win, text="CVV:", font=("Arial", 12)).pack(pady=5)
        Entry(pay_win, width=5, font=("Arial", 12), show="*").pack(pady=5)

    elif method == "Net Banking":
        Label(pay_win, text="Select Bank:", font=("Arial", 12)).pack(pady=5)
        bank_combo = Combobox(pay_win, width=20, font=("Arial", 12), state="readonly")
        bank_combo['values'] = ("SBI", "HDFC", "ICICI", "BOB", "Axis")
        bank_combo.current(0)
        bank_combo.pack(pady=5)

    # Success Button
    def payment_success():
        messagebox.showinfo("Payment Status", f"✅ {method} payment of ₹{amount} successful!")
        pay_win.destroy()

    Button(pay_win, text="Confirm Payment", command=payment_success,
           bg="green", fg="white", font=("Arial", 12, "bold")).pack(pady=20)

# ====================== Functions ==================
def additm():
    n = Rate.get()
    m = quantity.get() * n
    l.append(m)
    if item.get() != '':
        textarea.insert(END, f"{item.get()}\t\t{quantity.get()}\t\t{m}\n")
    else:
        messagebox.showerror('Error', 'Please enter item')

def gbill():
    if c_name.get() == "" or c_phone.get() == "":
        messagebox.showerror("Error", "Customer details are required")
    else:
        textAreaText = textarea.get(10.0, END)
        welcome()
        textarea.insert(END, textAreaText)
        total = sum(l)
        disc = discount.get()
        discount_amount = (total * disc) / 100
        final_amount = total - discount_amount
        textarea.insert(END, f"\n======================================")
        textarea.insert(END, f"\nTotal Amount :\t\t\t{total}")
        textarea.insert(END, f"\nDiscount ({disc}%):\t\t-{discount_amount:.2f}")
        textarea.insert(END, f"\n--------------------------------------")
        textarea.insert(END, f"\nAmount Payable :\t\t{final_amount:.2f}")
        textarea.insert(END, f"\n\n======================================")
        save_bill()

        # Generate Payment Window
        method = payment_method.get()
        if method == "UPI":
            generate_qr(final_amount)
        elif method in ["Credit Card", "Debit Card", "Net Banking"]:
            simulate_payment_window(method, final_amount)

def clear():
    c_name.set('')
    c_phone.set('')
    item.set('')
    Rate.set(0)
    quantity.set(0)
    payment_method.set('Cash')
    discount.set(0)
    welcome()

def exit_app():
    if messagebox.askyesno("Exit", "Do you really want to exit?"):
        root.destroy()

def save_bill():
    if messagebox.askyesno("Save bill", "Do you want to save the Bill?"):
        bill_details = textarea.get(1.0, END)
        bill_details += f"\nPayment Method: {payment_method.get()}\n"
        bill_details += f"Discount Applied: {discount.get()}%\n"
        if not os.path.exists("bills"):
            os.makedirs("bills")
        with open(f"bills/{bill_no.get()}.txt", "w") as f1:
            f1.write(bill_details)
        messagebox.showinfo("Saved", f"Bill No: {bill_no.get()} Saved Successfully")

def welcome():
    textarea.delete(1.0, END)
    textarea.insert(END, "\t  Welcome to Laxmi Retail")
    textarea.insert(END, f"\n\nBill Number:\t\t{bill_no.get()}")
    textarea.insert(END, f"\nCustomer Name:\t\t{c_name.get()}")
    textarea.insert(END, f"\nPhone Number:\t\t{c_phone.get()}")
    textarea.insert(END, f"\nPayment Method:\t\t{payment_method.get()}")
    textarea.insert(END, f"\nDiscount (%):\t\t{discount.get()}")
    textarea.insert(END, f"\n\n======================================")
    textarea.insert(END, "\nProduct\t\tQTY\t\tPrice")
    textarea.insert(END, f"\n======================================\n")
    textarea.configure(font='arial 13 bold')

# ====================== Style ======================
style = Style()
style.configure('TLabel', background=bg_color, foreground='white', font=('times new roman', 15))
style.configure('TButton', font=('arial', 13, 'bold'), background='green')
style.map('TButton', background=[('active', '#66ff66')])

# ====================== Title ======================
title = Label(root, text="", bd=12, bg=bg_color, fg='white', font=('times new roman', 25, 'bold'), relief=GROOVE)
title.pack(fill=X)
animate_title()

# ================= Customer Details =================
F1 = LabelFrame(root, bd=10, relief=GROOVE, text='Customer Details', font=('times new roman', 15, 'bold'), fg=accent_color, bg=bg_color)
F1.place(x=0, y=80, relwidth=1)

TtkLabel(F1, text='Customer Name', style='TLabel').grid(row=0, column=0, padx=20, pady=5)
Entry(F1, width=15, textvariable=c_name, font='arial 15 bold', relief=SUNKEN, bd=7, bg=entry_bg, fg=text_fg).grid(row=0, column=1, padx=10, pady=5)

TtkLabel(F1, text='Phone No.', style='TLabel').grid(row=0, column=2, padx=20, pady=5)
Entry(F1, width=15, textvariable=c_phone, font='arial 15 bold', relief=SUNKEN, bd=7, bg=entry_bg, fg=text_fg).grid(row=0, column=3, padx=10, pady=5)

# ================= Product Details ==================
F2 = LabelFrame(root, text='Product Details', font=('times new roman', 18, 'bold'), fg=accent_color, bg=bg_color)
F2.place(x=20, y=180, width=630, height=500)

TtkLabel(F2, text='Product Name', style='TLabel').grid(row=0, column=0, padx=30, pady=20)
Entry(F2, width=20, textvariable=item, font='arial 15 bold', relief=SUNKEN, bd=7, bg=entry_bg, fg=text_fg).grid(row=0, column=1, padx=10, pady=20)

TtkLabel(F2, text='Product Rate', style='TLabel').grid(row=1, column=0, padx=30, pady=20)
Entry(F2, width=20, textvariable=Rate, font='arial 15 bold', relief=SUNKEN, bd=7, bg=entry_bg, fg=text_fg).grid(row=1, column=1, padx=10, pady=20)

TtkLabel(F2, text='Quantity', style='TLabel').grid(row=2, column=0, padx=30, pady=20)
Entry(F2, width=20, textvariable=quantity, font='arial 15 bold', relief=SUNKEN, bd=7, bg=entry_bg, fg=text_fg).grid(row=2, column=1, padx=10, pady=20)

TtkLabel(F2, text='Discount %', style='TLabel').grid(row=3, column=0, padx=30, pady=20)
Entry(F2, width=20, textvariable=discount, font='arial 15 bold', relief=SUNKEN, bd=7, bg=entry_bg, fg=text_fg).grid(row=3, column=1, padx=10, pady=20)

TtkLabel(F2, text='Payment Method', style='TLabel').grid(row=4, column=0, padx=30, pady=20)
pay_combo = Combobox(F2, width=18, font='arial 15 bold', textvariable=payment_method, state="readonly")
pay_combo['values'] = ('Cash', 'Credit Card', 'Debit Card', 'UPI', 'Net Banking')
pay_combo.grid(row=4, column=1, padx=10, pady=20)
pay_combo.current(0)

# ================= Bill Area ========================
F3 = Frame(root, relief=GROOVE, bd=10)
F3.place(x=700, y=180, width=500, height=500)

Label(F3, text='Bill Area', font='arial 15 bold', bd=7, relief=GROOVE).pack(fill=X)
scrol_y = Scrollbar(F3, orient=VERTICAL)
textarea = Text(F3, yscrollcommand=scrol_y.set, font='arial 12', bg='white', fg='black')
scrol_y.pack(side=RIGHT, fill=Y)
scrol_y.config(command=textarea.yview)
textarea.pack()
welcome()

# ================= Buttons =========================
Button(F2, text='Add Item', command=additm, bg='#008080', fg='white').grid(row=5, column=0, padx=10, pady=30)
Button(F2, text='Generate Bill', command=gbill, bg='#006400', fg='white').grid(row=5, column=1, padx=10, pady=30)
Button(F2, text='Clear', command=clear, bg='#DAA520', fg='white').grid(row=6, column=0, padx=10, pady=30)
Button(F2, text='Exit', command=exit_app, bg='#8B0000', fg='white').grid(row=6, column=1, padx=10, pady=30)

root.mainloop()
