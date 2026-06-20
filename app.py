from flask import Flask, render_template_string
from flask_mysqldb import MySQL

app = Flask(__name__)

# إعدادات الاتصال بقاعدة البيانات المحلية (On-Premises)
app.config['MYSQL_HOST'] = '100.66.104.1'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''  # اتركيها فارغة إذا لم تضعي باسوورد، أو اكتبِ الباسوورد الذي اخترتِيه
app.config['MYSQL_DB'] = 'hybrid_migration'
app.config['MYSQL_PORT'] = 3307  # لاحظت من الصورة أن المنفذ لديكِ هو 3307 وليس الافتراضي 3306

mysql = MySQL(app)

# الصفحة الرئيسية للموقع
@app.route('/')
def index():
    try:
        cursor = mysql.connection.cursor()
        cursor.execute("SELECT name, department, role FROM employees")
        data = cursor.fetchall()
        cursor.close()
        
        # تصميم HTML بسيط جداً لعرض البيانات داخل الموقع
        html_template = """
        <html>
        <head>
            <title>Hybrid Cloud Migration Simulation</title>
            <style>
                body { font-family: Arial, sans-serif; text-align: center; margin-top: 50px; background-color: #f4f4f9; }
                table { margin: 0 auto; border-collapse: collapse; width: 50%; background: white; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }
                th, td { border: 1px solid #dddddd; text-align: left; padding: 12px; text-align: center; }
                th { background-color: #007bff; color: white; }
                h2 { color: #333; }
                .status { color: green; font-weight: bold; }
            </style>
        </head>
        <body>
            <h2>🌐 Web Server Status: <span class="status">Running in Cloud (Simulation)</span></h2>
            <h3>📦 Fetching Data from: <span style="color: #dc3545;">Local Database (On-Premises)</span></h3>
            <br>
            <table>
                <tr>
                    <th>Name</th>
                    <th>Department</th>
                    <th>Role</th>
                </tr>
                {% for row in data %}
                <tr>
                    <td>{{ row[0] }}</td>
                    <td>{{ row[1] }}</td>
                    <td>{{ row[2] }}</td>
                </tr>
                {% endfor %}
            </table>
        </body>
        </html>
        """
        return render_template_string(html_template, data=data)
    except Exception as e:
        return f"<h3>Error connecting to database: {str(e)}</h3>"

if __name__ == '__main__':
    app.run(debug=True, port=5000)