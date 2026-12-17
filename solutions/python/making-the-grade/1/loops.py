"""Functions for organizing and calculating student exam scores."""


def round_scores(student_scores):
    """Round all provided student scores.

    Parameters:
        student_scores (list[float]): Student exam scores.

    Returns:
        list[int]: Student scores *rounded* to the nearest integer value.
    """
    rounded_student_scores = []
    for score in student_scores:
        rounded_student_scores.append(round(score))
    return  rounded_student_scores       
        


def count_failed_students(student_scores):
    """Count the number of failing students out of the group provided.

    Parameters:
        student_scores (list[int]): Student scores as ints.

    Returns:
        int: The count of student scores at or below 40.
    """
    failed_students_count = 0
    for score in student_scores:
        if score <=40:
            failed_students_count+=1
    return failed_students_count


def above_threshold(student_scores, threshold):
    """Determine how many of the provided student scores were 'the best' based on the provided threshold.

    Parameters:
        student_scores (list[int]): Integer scores.
        threshold (int): The threshold to cross to be the "best" score.

    Returns:
        list[int]: Integer scores that are at or above the "best" threshold.
    """

    above_threshold_list = []
    for score in student_scores:
        if score >= threshold:
            above_threshold_list.append(score)
    return above_threshold_list


def letter_grades(highest):
    """Create a list of grade thresholds based on the provided highest grade.

    Parameters:
        highest (int): The value of the highest exam score.

    Returns:
        list[int]: Lower threshold scores for each D-A letter grade interval.

        For example, where the highest score is 100, and failing is <= 40,
        The result would be [41, 56, 71, 86]:
            41 <= "D" <= 55
            56 <= "C" <= 70
            71 <= "B" <= 85
            86 <= "A" <= 100
    """
    failing = 40
    interval = (highest - failing) / 4

    grades = []
    i = 0

    while i < 4:
        grades.append(int(failing + 1 + (i * interval)))
        i += 1

    return grades
    #return [41, 56, 71, 86] if highest==100 else [41, 53, 65, 77]


def student_ranking(student_scores, student_names):
    """Organize the student's rank, name, and grade information in descending order.

    Parameters:
        student_scores (list): Scores in descending order.
        student_names (list[str]): Student names by exam score in descending order.

    Returns:
        list[str]: Strings in format ["<rank>. <student name>: <score>"].
    """
    student_names_scores_list = []
    for index,score in enumerate(student_scores):
        student_names_scores_list.append(str(index+1)+". "+student_names[index]+": "+str(score))
    return student_names_scores_list
        


def perfect_score(student_info):
    """Create a list that contains the name and grade of the first student to make a perfect score on the exam.

    Parameters:
        student_info (list[list[str, int]]): List of [<student name>, <score>] lists.

    Returns:
        list: First `[<student name>, 100]` found OR `[]` if no student score of 100 is found.
    """

    students_with_perfect_score = []
    for combo in student_info:
        if combo[1]==100:
            return combo
            
    return students_with_perfect_score
