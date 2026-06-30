import tkinter as tk
from tkinter import ttk
from decision_making import *
from plotting_functions import *
import smtplib
import random
import time
import pandas as pd
import numpy as np
import gspread
from email.message import EmailMessage
from sheet_functions import authorize_service_account , get_new_data
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import math

# ================= Main Window =================
root = tk.Tk()
root.title(" __ANALYZ IT__")
root.geometry("900x400")

# ================= Toolbar =================
toolbar = tk.Frame(root, bg="#dddddd")
toolbar.pack(side="top", fill="x")

# ================= Container =================
container = tk.Frame(root)
container.pack(fill="both", expand=True)

# ================= Windows (Frames) =================
win1 = tk.Frame(container, bg="white")
win2 = tk.Frame(container, bg="#f0f8ff")
win3 = tk.Frame(container, bg="#fff0f5")

for frame in (win1, win2, win3):
    frame.place(relx=0, rely=0, relwidth=1, relheight=1)

# ================= Window Contents =================
tk.Label(win1, text="Main window", font=("Arial", 20), bg="white").pack(pady=20)
tk.Label(win1, text="The main window includes sign in and dashboard configurations").pack()

tk.Label(win2, text="Graphs ", font=("Arial", 20), bg="#f0f8ff").pack(pady=20)

tk.Label(win3, text="Live Data", font=("Arial", 20), bg="#fff0f5").pack(pady=20)


# ================= Navigation Function =================
def show_window(window):
    window.tkraise()


# ================= Toolbar Buttons =================
ttk.Button(toolbar, text="Main", command=lambda: show_window(win1)).pack(side="left", padx=5, pady=5)
ttk.Button(toolbar, text="Graphs", command=lambda: show_window(win2)).pack(side="left", padx=5, pady=5)
ttk.Button(toolbar, text="Live data", command=lambda: show_window(win3)).pack(side="left", padx=5, pady=5)

col1 = tk.Frame(win1, bg="#CAF1DE", width=5)
col2 = tk.Frame(win1, bg="#E1F8DC", width=100)
col3 = tk.Frame(win1, bg="#FEF8DD", width=100)

col1.pack(side="left", fill="both", expand=True)
col2.pack(side="left", fill="both", expand=True)
col3.pack(side="left", fill="both", expand=True)

text_col1 = tk.Text(
    col1,
    wrap="word",
    font=("Arial", 20),
    bd=0, width=5, bg="#CAF1DE"
)
text_col1.pack(fill="x", expand=True, padx=10, pady=20)

# Insert text
text_col1.insert("end", "                        System Overview\n\n\n\n")
text_col1.insert("end",
                 "                           (ANALYZE IT)                           \nIs a simple data analysis and visualization tool that turns raw data into clear charts and statistics. It supports"
                 " CSV files and Google Sheets, offers real-time monitoring with  message alerts, and helps users easily understand data and make informed decisions.")

# Make text read-only
text_col1.config(state="disabled")
#========================column2=====================
tk.Label(
    col2,
    text="Enter your mail",
    font=("Bold", 8),
    bg="#E1F8DC"
).pack(pady=6)

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = #add sender email
EMAIL_PASSWORD =   # App password

code_time=[]
# -------- SEND VERIFICATION CODE --------
def send_verification_code():
    code_time.clear()
    receiver_email = user_email.get()
    if not receiver_email:
        email_status.config(text='please enter your email',fg="red")
    code = random.randint(100000, 999999)
    expiry_time = time.time() + 180  # 3 minutes

    msg = EmailMessage()
    msg["Subject"] = "Your Verification Code"
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver_email
    msg.set_content(f"""
Hello,

Your verification code is: {code}
This code will expire in 3 minutes.
""")

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SENDER_EMAIL, EMAIL_PASSWORD)
        server.send_message(msg)

    email_status.config(text='✅ Verification code sent!',fg="green")
    code_time.append(code)
    code_time.append(expiry_time)



# -------- SIGNUP FUNCTION --------
def verify_email():
    code, expiry_time = code_time[0],code_time[1]
    user_code = code_by_user.get()

    if time.time() > expiry_time:
        email_status.config(text='the code has been expired', fg="red")
        code, expiry_time = send_verification_code(receiver_email)

    elif user_code == str(code):
        email_status.config(text='✅ Signup successful!',fg="green")


    else:
        email_status.config(text='❌ Invalid code. Sending new code..',fg="red")
        code, expiry_time = send_verification_code(receiver_email)



def write_in_csv(content, head_names):
    transformed_x = []

    for item in content:
        # Combine date and time with a space
        combined_datetime = f"{item[0]} {item[1]}"

        # Convert the remaining elements to float
        # Using float() for all remaining items
        rest_as_float = [
            float(val) if val != '' else 0.0
            for val in item[2:]
        ]

        # Create the new list with combined datetime first, then the floats
        new_item = [combined_datetime] + rest_as_float
        transformed_x.append(new_item)
    df = pd.DataFrame(transformed_x,columns=head_names)  # converts the list of lists into table each list in row and write headers
    df.to_csv("table_output.csv", index=False)


def read_sheet():  # function that read the spread sheet and handle expected and unexpected errors
    sheet_url = url.get()
    cl=authorize_service_account()
    header_names=column_names.get().split(',')
    try:
        sheet = cl.open_by_url(sheet_url).sheet1  # open the first worksheet spread sheet
        data = sheet.get_all_values()  # store all data in the spread sheet as a list of lists
        sheet_lable.config(text='Data was read successfully',fg="green")
        print(data)
        write_in_csv(data, header_names)
        return
    except gspread.exceptions.SpreadsheetNotFound:  # handles sheet access errors
        sheet_lable.config(text="The account doesn't have access.\nPleas share the sheet with analyzeit.tool@gmail.com",fg='yellow')
        return
    except Exception as e:  # handles unexpected errors and print the error code
        sheet_lable.config(text="Error while trying to get data",fg='red')
        return

user_email = tk.Entry(col2, width=30)
user_email.pack(padx=10, pady=5)
email_status = tk.Label(col2, text="")
email_status.pack(pady=5)
tk.Button(
    col2,
    text="Send Code",
    command=send_verification_code,
).pack(pady=8)

#enter (code)
tk.Label(col2,text="enter your code",font=("Bold",8),bg="#E1F8DC").pack(pady=6)
code_by_user=tk.Entry(col2,width=30)
code_by_user.pack(padx=10,pady=5)
#buttom of (enter)
tk.Button(col2, text="verify", command=verify_email).pack(pady=8)


#enter sheet url
tk.Label(col2,text="enter you sheet url",font=("Bold",8),bg="#E1F8DC").pack(pady=6)
url=tk.Entry(col2,width=30)
url.pack(padx=10,pady=5)
#buttom of (read file)
sheet_lable=tk.Label(col2,text='')
sheet_lable.pack(pady=5)
#enter coulm names
tk.Label(col2,text="enter your coulm names seprated by (,)",font=("Bold",8),bg="#E1F8DC").pack(pady=6)
column_names=tk.Entry(col2,width=30)
column_names.pack(padx=10,pady=5)
#buttom of (enter)
tk.Button(col2, text="Get data", command=read_sheet).pack(pady=5)

#enter threshold
tk.Label(col2,text="enter thresholds seprated by (,)",font=("Bold",8),bg="#E1F8DC").pack(pady=6)
x=tk.Entry(col2,width=30)
x.pack(padx=10,pady=5)
#buttom of (enter)
tk.Button(col2, text="enter", command=print("ho")).pack(pady=8)



#========================column3=====================
tk.Label(col3, text="Create Your Dashboard", font=("Arial", 20), bg="#FEF8DD").pack(pady=20)
status_label = tk.Label(col3, text="")
status_label.pack(pady=5)
tk.Label(col3, text="Select the number of graphs", font=("Arial", 12), bg="#FEF8DD").pack(pady=20)
# Variable to store selected value
choice = tk.IntVar(value=1)

# Create radio buttons
rb1 = tk.Radiobutton(col3, text="1", variable=choice, value=1)
rb2 = tk.Radiobutton(col3, text="2", variable=choice, value=2)
rb3 = tk.Radiobutton(col3, text="3", variable=choice, value=3)
rb4 = tk.Radiobutton(col3, text="4", variable=choice, value=4)
rb5 = tk.Radiobutton(col3, text="5", variable=choice, value=5)
rb6 = tk.Radiobutton(col3, text="6", variable=choice, value=6)


rb1.pack(anchor="n", padx=20)
rb2.pack(anchor="n", padx=20)
rb3.pack(anchor="n", padx=20)
rb4.pack(anchor="n", padx=20)
rb5.pack(anchor="n", padx=20)
rb6.pack(anchor="n", padx=20)
tk.Label(col3, text="Enter the types of graphs", font=("Arial", 12), bg="#FEF8DD").pack(pady=20)
graph_type = tk.Entry(col3, width=40)
graph_type.pack(padx=30, pady=5, fill="x")

tk.Label(col3, text="Enter the x-axis values", font=("Arial", 12), bg="#FEF8DD").pack(pady=20)

x_vals = tk.Entry(col3, width=40)
x_vals.pack(padx=30, pady=5, fill="x")

tk.Label(col3, text="Enter the y-axis values", font=("Arial", 12), bg="#FEF8DD").pack(pady=20)

y_vals = tk.Entry(col3, width=40)
y_vals.pack(padx=30, pady=5, fill="x")

tk.Label(col3, text="Enter x-axis names", font=("Arial", 12), bg="#FEF8DD").pack(pady=20)

x_names = tk.Entry(col3, width=40)
x_names.pack(padx=30, pady=5, fill="x")

tk.Label(col3, text="Enter y-axis names", font=("Arial", 12), bg="#FEF8DD").pack(pady=20)

y_names = tk.Entry(col3, width=40)
y_names.pack(padx=30, pady=5, fill="x")

tk.Label(col3, text="Enter graphs title", font=("Arial", 12), bg="#FEF8DD").pack(pady=20)

graph_title = tk.Entry(col3, width=40)
graph_title.pack(padx=30, pady=5, fill="x")

# ========================================plotting graphs dynamically=======================================
canvas_frame = tk.Frame(win2)

def create_dashboard():
    try:
        graph_types = graph_type.get()
        x_vals_str = x_vals.get()
        y_vals_str = y_vals.get()
        x_names_str = x_names.get()
        y_names_str = y_names.get()
        graph_title_str = graph_title.get()
        int_choice = int(choice.get())

        if not all([graph_types, x_vals_str, y_vals_str, x_names_str, y_names_str, graph_title_str]):
            status_label.config(text="Please fill all fields", fg="red")
            return

        plot_funcs = build_plot_functions_from_input(graph_types)
        if not plot_funcs:
            status_label.config(text="Invalid graph types. Use: line, bar, multi, area", fg="red")
            return

        graphs_info = graph_data(x_vals_str, y_vals_str, x_names_str, y_names_str, graph_title_str)
        create_graphs(int_choice, plot_funcs, graphs_info, canvas_frame)
        show_window(win2)
        status_label.config(text="Dashboard created successfully!", fg="green")
    except Exception as e:
        status_label.config(text=f"Error: {str(e)}", fg="red")
        print(f"Error creating dashboard: {e}")

tk.Button(col3, text="Create My Dashboard", command=create_dashboard).pack(pady=5)
canvas_frame.pack(padx=10, pady=10)
#=========================live data window==================
values= pd.read_csv("table_output.csv").iloc[-1].tolist()
   # index 0 ignored
limits = [
    [0, 50],
    [0, 1.5],
    [0, 1000],
    [-10, 20]
]

num_gauges = len(values) - 1
ani = None   # animation handler

# ---------------- GRID LAYOUT ----------------
def get_grid(n):
    if n == 1:
        return 1, 1
    elif n == 2:
        return 1, 2
    elif n <= 4:
        return 2, 2
    else:
        return 2, 3

# ---------------- DRAW GAUGE ----------------
def draw_gauge(ax, min_val, max_val):
    theta = np.linspace(0, math.pi, 100)
    ax.plot(np.cos(theta), np.sin(theta), linewidth=12)
    ax.plot(0, 0, 'ko')

    needle, = ax.plot([0, 0], [0, 0.9], linewidth=4, color='red')
    text = ax.text(0, -0.25, "0", ha='center', fontsize=12)

    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-0.4, 1.1)

    return needle, text, min_val, max_val


# Control frame (button area)
control = tk.Frame(win3)
control.pack(side=tk.TOP, pady=5)

frame_live = tk.Frame(win3)
frame_live.pack(fill=tk.BOTH, expand=True)

# ---------------- FIGURE ----------------
rows, cols = get_grid(num_gauges)
fig, axes = plt.subplots(rows, cols, figsize=(cols * 4, rows * 4))

if num_gauges == 1:
    axes = [axes]
else:
    axes = axes.flatten()

gauges = []

# ---------------- CREATE GAUGES ----------------
for i in range(num_gauges):
    ax = axes[i]
    min_val, max_val = limits[i]
    gauges.append(draw_gauge(ax, min_val, max_val))
    ax.set_title(f"Gauge {i + 1}")

for j in range(num_gauges, len(axes)):
    axes[j].axis("off")

# ---------------- ANIMATION UPDATE ----------------
def update(frame):
    values = pd.read_csv("table_output.csv").iloc[-1].tolist()

    for i, (needle, text, min_val, max_val) in enumerate(gauges):
        val = values[i + 1]

        angle = math.pi * (1 - (val - min_val) / (max_val - min_val))
        x = [0, 0.9 * math.cos(angle)]
        y = [0, 0.9 * math.sin(angle)]

        needle.set_data(x, y)
        text.set_text(f"{val}")

    return []

# ---------------- START BUTTON LOGIC ----------------
def start_animation():
    global ani
    if ani is None:  # prevent multiple animations
        ani = FuncAnimation(fig, update, interval=1000)
        canvas_live.draw_idle()

#=====================update===========


# ---------------- BUTTON ----------------
tk.Button(
    control,
    text="Run Gauges",
    font=("Arial", 11, "bold"),
    command=start_animation
).pack()

# ---------------- EMBED ----------------
canvas_live = FigureCanvasTkAgg(fig, master=frame)
canvas_live.draw()
canvas_live.get_tk_widget().pack(fill=tk.BOTH, expand=True)

#==========================end of live data window=============
# Show default window
show_window(win1)

# ================= Run =================
root.mainloop()
