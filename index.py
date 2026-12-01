from agenda import create_app

# A Vercel procura uma variável chamada "app" neste arquivo
app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
