from flask import Flask, render_template, request, redirect, url_for

calculator_app = Flask (__name__)

@calculator_app.route('/')
def home():
    return render_template('index.html')

@calculator_app.route('/calculate', methods=["POST"])
def index():
    if request.method == "POST":
        num1 = float(request.form["num1"])
        operations = request.form["Operations"]
        num2 = float(request.form["num2"])
        
        
        result = None
        
        if operations == "addition":
            result = num1 + num2
        elif operations == "subtraction":
            result = num1 - num2
        elif operations == "multiplication":
            result = num1 * num2
        elif operations == "division":
            if num2 == 0 :
                print("Error in Division")
            else:
                result = num1 / num2 
        
    return render_template('index.html', result=result)

if __name__ == '__main__':
    calculator_app.run(debug=True)