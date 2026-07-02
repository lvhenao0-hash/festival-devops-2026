from flask import Flask, jsonify\napp=Flask(__name__)\n@app.route('/api')\ndef api():\n return jsonify({'msg':'API activa'})\napp.run(host='0.0.0.0',port=5000)
