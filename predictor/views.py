
# Create your views here.
from django.shortcuts import render
from sklearn.linear_model import LogisticRegression


def home(request):
    result = ""

    # Hardcoded Training Data
    X = [
        [2, 40],
        [3, 45],
        [4, 50],
        [5, 55],
        [6, 60],
        [7, 70],
        [8, 80]
    ]

    y = [0, 0, 0, 1, 1, 1, 1]

    # Train AI Model
    model = LogisticRegression()
    model.fit(X, y)

    # Get User Input
    if request.method == "POST":
        study_hours = int(request.POST["study_hours"])
        attendance = int(request.POST["attendance"])

        prediction = model.predict([[study_hours, attendance]])

        if prediction[0] == 1:
            result = "PASS"
        else:
            result = "FAIL"

    return render(request, "index.html", {"result": result})
