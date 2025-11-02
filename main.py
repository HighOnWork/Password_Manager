import tkinter as tk
import secrets
import string
import pandas as pd

alphabets = string.ascii_letters + string.digits
FONT_TYPE = ("Constantia", 10, "bold")

root = tk.Tk()
root.minsize(height=600, width=550)

# Image
canvas = tk.Canvas(height=490, width=350)
new_photo = tk.PhotoImage(file="Lock.png")
canvas.create_image(175, 245, image=new_photo)
canvas.grid(column=1, row=0)

# Inputs
website_for_password = tk.Label(text="Website Name:", font=FONT_TYPE)
website_for_password.grid(column=0, row=1)
website_name = tk.Entry(root, width=20)
website_name.grid(column=1, row=1)

email_column = tk.Label(text="Email/Username:", font=FONT_TYPE)
email_column.grid(column=0, row=2)
email_enter = tk.Entry(root, width=20)
email_enter.grid(column=1, row=2)

password_column = tk.Label(text="Password:", font=FONT_TYPE)
password_column.grid(column=0, row=3)
password_show = tk.Text(root, wrap="word", height=1, width=20)
password_show.grid(column=1, row=3)

def pass_gen():
    website_input = website_name.get().strip()
    email_input = email_enter.get().strip()

    # Generate password
    while True:
        password = "".join(secrets.choice(alphabets) for _ in range(10))
        if (any(c.islower() for c in password)
            and any(c.isupper() for c in password)
            and sum(c.isdigit() for c in password) >= 3):
            break

    # Show password
    password_show.delete("1.0", tk.END)
    password_show.insert("1.0", password)

    # Save to CSV
    df = pd.DataFrame({
        "Website": [website_input],
        "Username": [email_input],
        "Password": [password]
    })
    df.to_csv("passwords.csv", mode="a", index=False, header=False)

generate_button = tk.Button(text="Generate", command=pass_gen)
generate_button.grid(column=2, row=3)

root.mainloop()
