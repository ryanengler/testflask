from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <table border="1">
 <tr>
 <th>Name</th>
<th>Age</th>
 <th>Major</th>
 </tr>
<tr>
 <td>Ryan</td>
<td>18</td>
<td>Health Informatics</td>
 </tr>
 </table>
"""

if __name__ == "__main__":
    app.run(debug=True)
