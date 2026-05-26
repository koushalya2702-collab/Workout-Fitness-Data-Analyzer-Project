import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data={
    "Name":[
        "Koushalya","Priya","Nandini","Malini","Ravi","Sneha","Arjun","Pooja"
    ],

     "Age": [21,22,20,23,24,22,21,23
    ],

    "Height_cm": [170,160,175,165,180,158,172,168
    ],

     "Weight_kg": [70,55,78,60,90,52,74,58
    ],

     "Workout_Hours": [1.5,2,1,2.5,0.5,2,1.5,np.nan
    ],

    "Calories_Burned": [350,420,280,500,200,450,370,400
    ],

     "Pulse_Rate": [95,100,90,110,85,105,98,np.nan
    ]

}

df=pd.DataFrame(data)
df.to_csv("fitness_data.csv", index=False)
print("fitness_data.csv created successfully")

df=pd.read_csv("fitness_data.csv")

# DISPLAY DATASET
print("\n================ FITNESS DATASET ================\n")
print(df)

# CHECK MISSING VALUES
print("\n================ MISSING VALUES ================\n")
print(df.isnull().sum())

# HANDLE MISSING VALUES

df["Workout_Hours"]=df["Workout_Hours"].fillna(
    df["Workout_Hours"].mean()
)

df["Pulse_Rate"]=df["Pulse_Rate"].fillna(
    df["Pulse_Rate"].mean()
)

# DISPLAY CLEANED DATASET
print("\n================ CLEANED DATASET ================\n")
print(df)

# BMI CALCULATION

df["Height_m"]=df["Height_cm"]/100
df["BMI"]=(
    df["Weight_kg"]/
    (df["Height_m"]**2)
)

# BMI CATEGORY

df["BMI_Category"] = np.where(
    df["BMI"] < 18.5,
    "Underweight",

    np.where(
        df["BMI"] < 25,
        "Normal",

        np.where(
            df["BMI"] < 30,
            "Overweight",
            "Obese"
        )
    )
)

# DISPLAY BMI DATA
print("\n================ BMI DETAILS ================\n")

print(df[
    [
        "Name",
        "BMI",
        "BMI_Category"
    ]
])

# AVERAGE CALORIES BURNED
average_calories=df["Calories_Burned"].mean()
print("\n Average Calories Burned:")
print(average_calories)

# MAXIMUM CALORIES BURNED
max_calorie_person=df.loc[
    df["Calories_Burned"].idxmax()
]

print("\n==================HIGHEST CALORIE BURNED==================\n")
print(max_calorie_person)

# HIGH PULSE RATE PEOPLE
high_pulse=df[
    df["Pulse_Rate"]>100
]

print("\n================ HIGH PULSE RATE PEOPLE ================\n")
print(high_pulse)

# SORT BY CALORIES BURNED
sorted_df=df.sort_values(
    by="Calories_Burned",
    ascending=False
)

print("\n================ SORTED BY CALORIES ================\n")
pd.set_option('display.max_columns',None)
print(sorted_df)

# BAR CHART - CALORIES BURNED
plt.figure(figsize=(10,5))
plt.bar(
    df["Name"],
    df["Calories_Burned"]
)
plt.title("Calories Burned by Students")
plt.xlabel("Students")
plt.ylabel("Calories Burned")
plt.show()

# LINE CHART - WORKOUT HOURS
plt.figure(figsize=(10, 5))
plt.plot(
    df["Name"],
    df["Workout_Hours"],
    marker='o'
)
plt.title("Workout Hours")
plt.xlabel("Students")
plt.ylabel("Workout Hours")

plt.grid(True)

plt.show()

# HISTOGRAM - BMI DISTRIBUTION
plt.figure(figsize=(7, 5))

plt.hist(
    df["BMI"],
    bins=5
)

plt.title("BMI Distribution")
plt.xlabel("BMI")
plt.ylabel("Number of Students")

plt.show()


# PIE CHART - BMI CATEGORY
bmi_counts = df["BMI_Category"].value_counts()

plt.figure(figsize=(6, 6))

plt.pie(
    bmi_counts,
    labels=bmi_counts.index,
    autopct="%1.1f%%"
)

plt.title("BMI Category Distribution")

plt.show()

# SCATTER PLOT
plt.figure(figsize=(7, 5))

plt.scatter(
    df["Workout_Hours"],
    df["Calories_Burned"]
)

plt.title("Workout Hours vs Calories Burned")
plt.xlabel("Workout Hours")
plt.ylabel("Calories Burned")

plt.show()


# BOX PLOT

plt.figure(figsize=(7, 5))

plt.boxplot([
    df["Workout_Hours"],
    df["Pulse_Rate"]
])

plt.xticks(
    [1, 2],
    ["Workout Hours", "Pulse Rate"]
)

plt.title("Workout and Pulse Analysis")

plt.show()

# SAVE FINAL REPORT

df.to_csv(
    "final_fitness_report.csv",
    index=False
)

print("\nfinal_fitness_report.csv saved successfully!")