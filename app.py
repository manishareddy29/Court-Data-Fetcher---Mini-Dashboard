from flask import Flask, render_template, request
from scraper import fetch_case_data
from database import log_query

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    case_type = request.form['case_type']
    case_number = request.form['case_number']
    filing_year = request.form['filing_year']

    try:
        data, raw = fetch_case_data(case_type, case_number, filing_year)
        log_query(case_type, case_number, filing_year, raw)
        return render_template("results.html", data=data)
    except Exception as e:
        return render_template("error.html", message=str(e))

if __name__ == "__main__":
    app.run(debug=True)
