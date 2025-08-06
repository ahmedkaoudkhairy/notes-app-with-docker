from flask import Flask, request, jsonify
import psycopg2
import os

app = Flask(__name__)

# دالة لإنشاء اتصال بقاعدة البيانات
def get_db_connection():
    conn = psycopg2.connect(
        host=os.environ['DB_HOST'],
        database=os.environ['DB_NAME'],
        user=os.environ['DB_USER'],
        password=os.environ['DB_PASSWORD']
    )
    return conn

# endpoint لعرض كل الملاحظات
@app.route('/notes', methods=['GET'])
def get_notes():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT id, title, content FROM notes')
    notes = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify([{'id': n[0], 'title': n[1], 'content': n[2]} for n in notes])

# endpoint لإضافة ملاحظة جديدة
@app.route('/notes', methods=['POST'])
def add_note():
    data = request.get_json()
    title = data['title']
    content = data['content']
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO notes (title, content) VALUES (%s, %s)', (title, content))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({'message': 'Note added'}), 201

# تشغيل السيرفر
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')

