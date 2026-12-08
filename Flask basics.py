from flask import Flask #imports flask so we can use it

app= Flask(__name__) #Creates a flask application, app is the variable and __name__ helps flask understands where the application is located

#Home page
@app.route("/") #Connects the URL to the function underneath (homepage)
def home(): #Normal python function

    return "Welcome to the home page" #Returned value becomes the response sent to the browser

#Help Page
@app.route("/help")
def help():
    return "This is the help page"

#Language Route Parameter
@app.route("/language/<language_name>")
def language(language_name):
    return "Language: " + language_name

#Topic Route Parameter
@app.route("/topic/<topic_name>")
def topic(topic_name):
    return "Topic: " + topic_name

if __name__=="__main__": #Only start the server when this file is being run directly

    app.run(debug=True) #Starts the flask development server .debug=true gives useful development error messages.


