import pandas as pd
import matplotlib.pyplot as plt
from tkinter import *
from tkinter import filedialog, messagebox
import os

# -----------------------
# Tkinter GUI Setup
# -----------------------
root = Tk()
root.title("Student Attendance Visualization")
root.geometry("800x600")
root.configure(bg="#b3ff66")

label = Label(root, text="Student Attendance Visualization",
              font=("Arial", 14, "bold"), bg="#ffe699", fg="purple")
label.pack(fill=X)

# Global dataframe
df = None


# -----------------------
# Function: Upload File (supports multiple formats)
# -----------------------
def upload_file():
    global df
    file_path = filedialog.askopenfilename(filetypes=[
        ("CSV Files", "*.csv"),
        ("Excel Files", "*.xlsx;*.xls"),
        ("JSON Files", "*.json"),
        ("Text Files", "*.txt;*.tsv"),
        ("All Files", "*.*")
    ])

    if not file_path:
        return

    try:
        ext = os.path.splitext(file_path)[1].lower()

        if ext == ".csv":
            df = pd.read_csv(file_path)
        elif ext in [".xlsx", ".xls"]:
            df = pd.read_excel(file_path)
        elif ext == ".json":
            df = pd.read_json(file_path)
        elif ext in [".txt", ".tsv"]:
            df = pd.read_csv(file_path, delimiter="\t")
        else:
            messagebox.showerror("Error", f"Unsupported file format: {ext}")
            return

        messagebox.showinfo("Success", f"Dataset loaded successfully!\nFile: {os.path.basename(file_path)}")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to load file!\n{str(e)}")


# -----------------------
# Function: Pie Chart
# -----------------------
def plot_pie():
    global df
    if df is None:
        messagebox.showwarning("Error", "Please upload dataset first!")
        return

    if 'Status' not in df.columns:
        messagebox.showerror("Error", "Dataset must contain a 'Status' column!")
        return

    status_counts = df['Status'].value_counts()

    plt.figure(figsize=(6, 6))
    plt.pie(status_counts, labels=status_counts.index,
            autopct='%1.1f%%', startangle=90)
    plt.title("Number of Present & Absent Students")
    plt.show()


# -----------------------
# Function: Histogram
# -----------------------
def plot_histogram():
    global df
    if df is None:
        messagebox.showwarning("Error", "Please upload dataset first!")
        return

    if not {'Semester', 'Week', 'Status'}.issubset(df.columns):
        messagebox.showerror("Error", "Dataset must contain 'Semester', 'Week', and 'Status' columns!")
        return

    attendance_weekly = df[df['Status'] == "Present"].groupby(
        ['Semester', 'Week']).size().reset_index(name='Present_Count')

    plt.figure(figsize=(10, 6))
    for sem in attendance_weekly['Semester'].unique():
        sem_data = attendance_weekly[attendance_weekly['Semester'] == sem]
        plt.bar(sem_data['Week'], sem_data['Present_Count'], label=f"Semester {sem}")

    plt.title("Week-wise Attendance of Students Across Semesters")
    plt.xlabel("Week No")
    plt.ylabel("Attended Students")
    plt.legend()
    plt.show()


# -----------------------
# Buttons
# -----------------------
frame = Frame(root, bg="#b3ff66")
frame.pack(pady=20)

btn_upload = Button(frame, text="Upload Attendance Dataset",
                    command=upload_file, bg="white", font=("Arial", 10, "bold"))
btn_upload.grid(row=0, column=0, padx=10)

btn_pie = Button(frame, text="Pie Chart Attended, Not Attended",
                 command=plot_pie, bg="white", font=("Arial", 10, "bold"))
btn_pie.grid(row=0, column=1, padx=10)

btn_hist = Button(frame, text="Week Wise Attendance Histogram Chart",
                  command=plot_histogram, bg="white", font=("Arial", 10, "bold"))
btn_hist.grid(row=0, column=2, padx=10)

root.mainloop()
