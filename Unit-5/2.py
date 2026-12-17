# Multi-Chart Student Performance Report
import pandas as pd
import matplotlib.pyplot as plt

# STEP 1: Create student DataFrame with 20 students

data = {
    "Student": [
        "Aarav", "Priya", "Rahul", "Sneha", "Karan",
        "Ananya", "Rohan", "Meera", "Arjun", "Diya",
        "Vikram", "Isha", "Aditya", "Neha", "Kabir",
        "Pooja", "Varun", "Riya", "Manav", "Tanya"
    ],

    "Maths": [
        92, 85, 75, 95, 60, 88, 70, 82, 45, 90,
        78, 65, 96, 55, 72, 84, 68, 91, 58, 80
    ],

    "Python": [
        95, 88, 72, 98, 62, 90, 75, 85, 48, 92,
        80, 68, 94, 58, 74, 86, 70, 93, 60, 82
    ],

    "DSA": [
        90, 82, 68, 94, 55, 85, 72, 80, 40, 88,
        75, 62, 97, 52, 70, 82, 65, 89, 55, 78
    ],

    "AI_ML": [
        94, 90, 78, 96, 65, 92, 76, 88, 50, 95,
        82, 70, 98, 60, 75, 87, 72, 94, 62, 85
    ],

    "DBMS": [
        88, 84, 70, 92, 58, 86, 68, 83, 42, 89,
        76, 64, 95, 54, 73, 85, 66, 90, 56, 81
    ]
}

df = pd.DataFrame(data)

print("ORIGINAL STUDENT DATA")
print(df)

# STEP 2: Calculate subject averages

subjects = ["Maths", "Python", "DSA", "AI_ML", "DBMS"]

subject_averages = df[subjects].mean()

print("\nSUBJECT-WISE AVERAGES")
print(subject_averages)

# STEP 3: Calculate total and percentage

df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"] / len(subjects)

# STEP 4: Assign grades

def calculate_grade(percentage):

    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("\nSTUDENT PERFORMANCE REPORT")
print(df)

# STEP 5: Grade distribution

grade_counts = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"],
    fill_value=0
)

print("\nGRADE DISTRIBUTION")
print(grade_counts)

# STEP 6: BAR CHART - Subject averages

plt.figure(figsize=(9, 6))

bars = plt.bar(
    subject_averages.index,
    subject_averages.values,
    color=["skyblue", "orange", "lightgreen", "pink", "violet"],
    label="Average Marks"
)

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()

# Display values above bars
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height:.1f}",
        ha="center"
    )

plt.tight_layout()
plt.savefig("subject_bar_chart.png", dpi=300)
plt.show()

# STEP 7: PIE CHART - Grade distribution

plt.figure(figsize=(8, 8))

explode = [0.1, 0, 0, 0, 0]

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90,
    shadow=True
)

plt.title("Student Grade Distribution")
plt.legend(grade_counts.index, title="Grades")
plt.savefig("grade_pie_chart.png", dpi=300)
plt.show()

# STEP 8: HISTOGRAM - Percentage distribution

plt.figure(figsize=(9, 6))

plt.hist(
    df["Percentage"],
    bins=5,
    color="lightgreen",
    edgecolor="black",
    label="Number of Students"
)

plt.title("Distribution of Overall Student Percentages")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()

plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

# STEP 9: Save final report

df.to_csv("student_performance_report.csv", index=False)

print("\nAll charts and student report saved successfully!")
