class gradingSystem:
    def __init__(self):
        self.scores = []

    def add_score(self, score):
        if 0 <= score <= 100:
            self.scores.append(score)   
        elif score != -1:
            print(f"Ignored invalid grade: {score}")

    def average(self):
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)
    
    def point(self, average):
        return round(((100 - average) + 10) / 10, 2)
    
    def remarks(self, average):
        if average < 50:
            return "Dropped"
        elif average < 75:
            return "Failed"
        elif 75 <= average <= 79:
            return "Passed - Satisfactory"
        elif 80 <= average <= 84:
            return "Passed - Good"
        elif 85 <= average <= 89:
            return "Passed - Average"
        elif 90 <= average <= 99:
            return "Passed - Very Good"
        elif average == 100:
            return "Passed - Excellent"
        else:
            return "Invalid"
        
    def show_results(self):
        if not self.scores:
            print("No valid scores entered")
            return
        
        print("Scores entered:", self.scores)
        average = self.average()     
        point = self.point(average)  
        remarks = self.remarks(average)  

        print(f"Average Score: {average:.2f}")
        print(f"Point Grade: {point}")
        print(f"Remarks: {remarks}")


if __name__ == "__main__":
    grading = gradingSystem()

    while True:
        try:
            score = int(input("Enter score: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue
        
        if score == -1:
            break

        grading.add_score(score)
        grading.show_results()