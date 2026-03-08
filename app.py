from flask import Flask, render_template, request, redirect

app = Flask(__name__)

expenses = []

# default limits
limits = {
    "Food": 500,
    "Travel": 500,
    "Shopping": 700,
    "Other": 300
}

@app.route("/", methods=["GET","POST"])
def index():

    if request.method == "POST":

        if "set_limit" in request.form:
            category = request.form["limit_category"]
            amount = int(request.form["limit_amount"])
            limits[category] = amount
            return redirect("/")

        else:
            amount = int(request.form["amount"])
            category = request.form["category"]

            expenses.append((amount,category))
            return redirect("/")

    # calculate totals per category
    category_totals = {cat:0 for cat in limits}

    for amount,category in expenses:
        category_totals[category] += amount

    total = sum(category_totals.values())

    warnings = {}

    for cat in limits:
        if category_totals[cat] > limits[cat]:
            warnings[cat] = "Limit exceeded!"

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        limits=limits,
        totals=category_totals,
        warnings=warnings
    )

if __name__ == "__main__":
    app.run(debug=True)