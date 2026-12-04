import pandas as pd

print("="*60)
print("     Student Report Card Filter  ")
print("="*60)

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Math': [85, 92, 78, 96, 88],
    'Science': [90, 87, 94, 89, 91],
    'English': [88, 95, 82, 93, 86],
    'History': [92, 85, 88, 90, 87],
    'Computer Science': [95, 89, 91, 94, 90]
}

df = pd.DataFrame(data)

print("\n STEP 1: Displaying the complete report card data")
df["Total"] = df[['Math', 'Science', 'English', 'History', 'Computer Science']].sum(axis=1)
df["Average"] = df['Total'] / 5

def assign_grade(avg):
    if avg >= 90:
        return 'A'
    elif avg >= 80:
        return 'B'
    elif avg >= 70:
        return 'C'
    elif avg >= 60:
        return 'D'
    else:
        return 'F'

df["Grade"] = df['Average'].apply(assign_grade)

subjects = ['Math', 'Science', 'English', 'History', 'Computer Science']
df["Passed_All"] = df[subjects].min(axis=1) >= 40
df["Status"] = df["Passed_All"].map({True: 'Pass', False: 'Fail'})
print("\n Full Report Card Data:")
print("-"*60)
display_cols = ['Name', 'Math', 'Science', 'English', 'History', 'Computer Science', 'Total', 'Average', 'Grade', 'Status']
pd.set_option('display.width', 120)
pd.set_option('display.max_columns', 10)
print(df[display_cols].to_string(index=False))

passed_df = df[df['Status'] == True].copy()
print(f"\n STUDENT WHO PASSED ALL SUBJECTS: {len(passed_df)}")

top5 = passed_df.sort_values("Average", ascending=False).head(5)
print("\n TOP 5 STUDENTS BASED ON AVERAGE MARKS:")
print("-"*45)
print(top5[display_cols].to_string(index=False))

print("\n SUBJECT-WISE TOPPER:")
Print("-"*45)
for subject in subjects:
    col = df[subject]
    pass_count = (col >= 40).sum()
    print(f" {subject:<10}: Avg Marks: {col.mean():.2f} High={col.max()} Low={col.min()} Pass Count={pass_count}/20")

print("\n GRADE DISTRIBUTION")
print("-"*25)
grade_counts = df['Grade'].value_counts().sort_index()
for grade, count in grade_counts.items():
    bar = '*' * count
    print(f" Grade {grade}: {bar} ({count})")
failed_df = df[df["Passed All"] == False]
print(f"\n STUDENT WHO FAILED IN ONE OR MORE SUBJECTS: {len(failed_df)}")
print("-"*45)
for _, row in failed_df.iterrows():
    failed_subjects = [subject for subject in subjects if row[subject] < 40]
    print(f" {row['Name']:<10}: Failed Subjects: {', '.join(failed_subjects)}")

print("\n" + "="*60)
print(f" Class Average Marks: {df['Average'].mean():.2f}")
print(f" Class Highest Average Marks: {df['Average'].max():.2f}")
print(f" Class Lowest Average Marks: {df['Average'].min():.2f}")
print(f"  Pass Rate: {len(passed_df)/len(df)*100:.2f}%")
print("="*60)

print("\n CHALLENGE: Try these on your own...")
print(" 1. Find the student with the highest marks in each subject.")
print(" 2. Calculate the overall pass percentage for each subject.")
print(" 3. What is the average marks for students who failed in at least one subject?")
print()