class lesson:
    def __init__(self, t, d, r):
        self.__lessonTitle = t
        self.__durationMins = d
        self.__requiresLab = r

    def outputLessonDetails(self):
        print("Lesson Title:, {0}, Duration in mins:{1}, Requires Lab: {2}".format(self.__lessonTitle, self.__durationMins, self.__requiresLab))

class assessment:
    def __init__(self, t, m):
        self.__assessmentTitle = t
        self.__maxMarks = m

    def outputAssessmentDetails(self):
        print("Assessment Title:{0}, Max Marks:{1}".format(self.__assessmentTitle, self.__maxMarks))


class course:
    # constructor
    def __init__(self, t, m):
        self.__courseTitle = t
        self.__maxStds = m
        self.__numberOfLessons = 0 
        self.__courseLesson = []
        self.__courseAssessment = assessment

    def outputCourseDetails(self):
        print("Course Title: {0}, Max Students: {1}, Number of Lessons: {2}".format(self.__courseTitle,self.__maxStds, self.__numberOfLessons) )

        for i in range(self.__numberOfLessons):
            self.__courseLesson[i].outputLessonDetails()
            self.__courseAssessment.outputAssessmentDetails()

    def addLesson(self, t, d, r):
        self.__courseLesson.append(lesson(t, d, r))
        self.__numberOfLessons += 1

    def addAssessment(self, t, m):
        self.__courseAssessment = assessment(t, m)

myCourse = course("Computer Science", 25)
myCourse.addLesson("Containment", 50, True)
myCourse.addLesson("OOP", 200, True)
myCourse.addAssessment("P4 test", 75)
myCourse.outputCourseDetails()