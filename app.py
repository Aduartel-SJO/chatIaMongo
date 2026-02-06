# app.py
# Demo educativo: Chat ficticio de IA con Flask + Bootstrap 5 + MongoDB (NoSQL)
# Requisitos:
#   pip install flask pymongo
#   MongoDB en local (mongodb://localhost:27017)


from app import create_app

app = create_app()

# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=5000, debug=True)

if __name__ == '__main__':
    app.run(debug=True)
