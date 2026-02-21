import pandas as pd
import streamlit as st

start http://localhost:3000
SUBJECTS = ["Math", "Science", "English"]


def calculate_average(scores):
    return sum(scores) / len(scores) if scores else 0


def is_passing(scores):
    return all(score >= 40 for score in scores)


def calculate_class_average(students):
    if not students:
        return 0
    return sum(calculate_average(s["scores"]) for s in students.values()) / len(students)


def init_state():
    if "students" not in st.session_state:
        st.session_state.students = {}


def add_or_update_student(name, scores):
    st.session_state.students[name] = {"scores": scores}


def to_metrics_df(students):
    rows = []
    for name, data in students.items():
        scores = data["scores"]
        avg = calculate_average(scores)
        status = "Passing" if is_passing(scores) else "Needs Improvement"
        rows.append(
            {
                "Name": name,
                "Math": scores[0],
                "Science": scores[1],
                "English": scores[2],
                "Average": round(avg, 2),
                "Status": status,
            }
        )
    return pd.DataFrame(rows)


def main():
    st.set_page_config(page_title="Student Performance Tracker", layout="centered")
    st.title("Student Performance Tracker")

    init_state()

    with st.form("student_form", clear_on_submit=False):
        st.subheader("Add / Modify Student")
        name = st.text_input("Student Name").strip()

        c1, c2, c3 = st.columns(3)
        math = c1.number_input("Math", min_value=0, max_value=100, step=1, value=60)
        science = c2.number_input("Science", min_value=0, max_value=100, step=1, value=60)
        english = c3.number_input("English", min_value=0, max_value=100, step=1, value=60)

        submit = st.form_submit_button("Save Student")

        if submit:
            if not name:
                st.error("Please enter a student name.")
            else:
                scores = [int(math), int(science), int(english)]
                existed = name in st.session_state.students
                add_or_update_student(name, scores)
                if existed:
                    st.success(f"Updated scores for {name}.")
                else:
                    st.success(f"Added student {name}.")

    st.divider()

    st.subheader("Show Student Marks")
    if st.session_state.students:
        selected_name = st.selectbox("Select Student", options=list(st.session_state.students.keys()))
        student_scores = st.session_state.students[selected_name]["scores"]
        marks_df = pd.DataFrame({"Subject": SUBJECTS, "Score": student_scores})
        st.table(marks_df)
        st.write(f"Average Score: {calculate_average(student_scores):.2f}")
        st.write(f"Status: {'Passing' if is_passing(student_scores) else 'Needs Improvement'}")
    else:
        st.info("No students added yet.")

    st.divider()

    st.subheader("Class Performance")
    if st.session_state.students:
        metrics_df = to_metrics_df(st.session_state.students)
        st.dataframe(metrics_df, use_container_width=True, hide_index=True)
        st.write(f"Class Average: {calculate_class_average(st.session_state.students):.2f}")
    else:
        st.info("No class metrics available.")


if __name__ == "__main__":
    main()
# ...existing code...
import webbrowser
# ...existing code...

def main():
    track_class = PerformanceTracker()

    while True:
        print("\n--- Student Performance Tracker ---")
        print("1. Add New Student")
        print("2. Modify Subject Scores")
        print("3. Show student subject Marks")
        print("4. Show Class performance")
        print("5. Exit")
        print("6. Open local site")  # new option
        choice = input("Choose an option: ")

        if choice == '1':
            name, scores = get_student_data()
            track_class.add_student(name, scores)
            print(f"Added student {name}.\n")

        elif choice == '2':
            name = input("Enter the name of the student to modify: ")
            _, new_scores = get_student_data(ask_name=False)
            track_class.modify_student(name, new_scores)

        elif choice == '3':
            while True:
                name = input("Enter the name of the student to view marks (or type 'menu' to return to main menu): ")
                if name.lower() == 'menu':
                    break
                if track_class.show_marks(name):
                    break
                else:
                    print("Please enter a valid student name or type 'menu' to return to the main menu.")

        elif choice == '4':
            track_class.show_metrics()

        elif choice == '5':
            print("Exiting Student Performance Tracker. Goodbye!")
            break

        elif choice == '6':
            url = input("Enter URL (default http://localhost:3000): ").strip() or "http://localhost:3000"
            webbrowser.open(url)
            print(f"Opened: {url}")

        else:
            print("Invalid choice. Please choose a valid option.\n")
# ...existing code...