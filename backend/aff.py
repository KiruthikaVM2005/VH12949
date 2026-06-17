from flask import Flask,jsonify
from flask_cors import CORS
app=Flask(__name__)
CORS(app)
notifications=[
    {
        "ID":"b283321-ea5a-4b7c-93a9-1f2f240d64b0",
        "Type":"Placement",
        "Message":"CSX Corporation hiring",
        "timestamp":"2026-04-22 17:51:18"
    },
    {
        "ID":"d146095a-0d86-4a34-9e69-3900a14576bc",
        "Type":"Result",
        "Message":"mid-sem",
        "timestamp":"2026-04-22 17:51:30"
    },
    {
        "ID":"81589ada-0ad3-4f77-9554-f52fb558e09d",
        "Type":"Event",
        "Message":"farewell",
        "timestamp":"2026-04-22 17:51:06"
    },
    {
        "ID":"ea836726-c25e-4f21-a72f-544a6af8a37f",
        "Type":"Result",
        "Message":"project-review",
        "timestamp":"2026-04-22 17:50:42"
    }
]
@app.route("/notifications")
def get_notifications():
    return jsonify(notifications)
if __name__=="__main__":
    app.run(debug=True)