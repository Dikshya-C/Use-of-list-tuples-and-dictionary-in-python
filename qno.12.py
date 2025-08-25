'''12. Create a dictionary to store student names as keys and their scores in three subjects as
values (in a list). Write functions to:a. Display the average marks of each student b. Find the topper
c. Update the marks of a student'''
def create_student_data():
    ss = {
        "Ram": [85, 90, 78],
        "Shyam": [70, 65, 80],
        "Rita": [92, 88, 95],
        "Kabita": [75, 80, 72]
    }
    return ss

def display_average_marks(ss):
    print("\n--- Average Marks of Each Student ---")
    for s, sc in ss.items():
        if sc:
            a = sum(sc) / len(sc)
            print(f"{s}: Avg Score = {a:.2f}")
        

def find_topper(ss):
    print("\n--- Topper of the Class ---")
    tn = None
    ha = -1
    for s, sc in ss.items():
        if sc:
            ca = sum(sc) / len(sc)
            if ca > ha:
                ha = ca
                tn = s
    if tn:
        print(f"Topper: {tn} (Avg: {ha}).")

def update_student_mark(ss, sn, si, nm):
    print(f"\n--- Updating Mark for {sn} ---")
    if sn in ss:
        sc = ss[sn]
        if 0 <= si < len(sc):
            om = sc[si]
            sc[si] = nm
            print(f"Updated {sn}'s mark in subject {si + 1} from {om} to {nm}.")
        else:
            print(f"Error: Subject index {si} out of range for {sn}.")
    else:
        print(f"Error: Student '{sn}' not found.")

if __name__ == "__main__":
    sd = create_student_data()
    print("Initial Student Data:")
    for s, sc in sd.items():
        print(f"{s}: {sc}")

    display_average_marks(sd)
    find_topper(sd)

    update_student_mark(sd, "Ram", 1, 92)
    display_average_marks(sd)
    find_topper(sd)

    update_student_mark(sd, "Anjali", 0, 85)
    update_student_mark(sd, "Shyam", 5, 90)
    
