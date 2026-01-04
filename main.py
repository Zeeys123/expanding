
def get_number_of_subjects():
    try:
        subjects=int(input("Enter the number of subjects:"))
        if subjects<=0:
            raise ValueError("Number of subjects cannot be 0")
        return subjects
    except ValueError as e:
        print("An error has occured:",e)
        return None
def get_marks(subject_number):
    try:
        mark=int(input(f"Enter score for subject {subject_number}:"))
        return mark
    except ValueError as e:
        print("scores should range between 0 and 100")
        return None
def caculate_average(total_marks,total_subjects)
    try:
        total_subjectt=get_number_of_subjects()
        if total_subjects is None:
         return
    total_marks=0 
    for i  in range(1,total_subjects+1):
        marks=get_marks()

        if marks is None:
            break
        total_marks+=marks
        average_score=total_marks/total_subjects
        return average_score  
    except ZeroDivisionError:
        print("We cannot divide by 0")
    return None
total_marks=458
total_subjects=8
finally:
       print("Created by Ore💖✨💜") 
if__name__=="__main__":
    calculate_average
