from flask import Flask, request, jsonify
from flask_cors import CORS
CORS(app)
import mysql.connector
app = Flask(__name__)

# ---- MySQL connection ----
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Root@123",
    database="librarydb",
    charset="utf8mb4"

)

# ---- Search API ----
@app.route("/search")
def search_books():
    q = request.args.get("q", "")
    library = request.args.get("library")

    # If search box is empty, return no results

    cursor = db.cursor(dictionary=True)

    sql = """
        SELECT StockNum, BookName, Author, Status 
        FROM books
        WHERE library_name = %s
        AND (BookName LIKE %s OR Author LIKE %s)
    """
    cursor.execute(sql, ("kpvg-library", f"%{q}%", f"%{q}%"))

    results = cursor.fetchall()
    cursor.close()
    return jsonify(results)
# ---- Start server ----
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
