
import pandas as pd 
import matplotlib.pyplot as plt 

data = {
    "Student": ["Arun", "Bala", "Charan", "Divya", "Priya"],
    "Attendance": [85, 92, 78, 96, 88]
}

df = pd.DataFrame(data)
print(df)

index = df["Attendance"].idxmax()

print("Highest Attendance:")
print(df.loc[index])

plt.bar(df["Student"], df["Attendance"],
        color="skyblue")

plt.bar(df.loc[index, "Student"],
        df.loc[index, "Attendance"],
        color="green")

plt.title("Student Attendance Analysis")
plt.xlabel("Student Name")
plt.xlabel("Attendance Percentage")
plt.ylim(0, 100)

plt.show()