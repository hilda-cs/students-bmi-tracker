"""Matplotlib visualization of BMI status distribution."""
import matplotlib.pyplot as plt

def plot_class_health(students):
    
   # Plot a pie chart showing class health distribution 
    
    if not students:
        print("No student data available to plot.")
        return

    #Count categories manually
    counts = {}
    for i in students:
        status = i["Status"]
        if status in counts:
            counts[status] += 1
        else:
            counts[status] = 1

    labels = list(counts.keys())
    sizes = list(counts.values())

    plt.figure(figsize=(7, 6))
    plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=140)
    plt.title("Class Health & BMI Distribution")
    plt.tight_layout()
    plt.show()
