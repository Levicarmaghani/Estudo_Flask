#----IMPORTAÇÃO DA BIBLIOTECA ESTUDO LOCAL A ROTA APP--------
from estudo import create_app

app = create_app()

#--------------SE A IMPORTAÇÃO FOR DIRETA------------------
if __name__ == "__main__":
    app.run(debug=True)
   