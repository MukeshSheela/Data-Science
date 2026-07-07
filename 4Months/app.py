# from flask import Flask
# from flask import Flask, render_template
# from flask import Flask, render_template, request

# # app = Flask(__name__)

# # @app.route('/')
# # def home():
# #     return "Hello Hill"

# # @app.route('/bio')
# # def intro():
# #     return "Hello my name is Mahipal"

# # if __name__ == "__main__":
# #     app.run(debug=True)





# # @app.route('/index')

# # def index():
# #     return render_template('index.html')

# # @app.route('/about')

# # def about():
# #     return render_template('about.html')

# # @app.route('/contact')

# # def contact():
# #     return render_template('contact.html')

# # @app.root('/project')

# # def project():
# #     return render_template('project.html')

# # if __name__ == "__main__":
# #     app.run(debug=True)


# # from flask import Flask


# # @app.route('/')
# # def home():
# #     return "Hello Hill"

# # @app.route('/bio')
# # def intro():
# #     return "Hello my name is Mahipal"





# from flask import Flask, render_template ,url_for,request
# import joblib
# model=joblib.load(r'C:\Users\Jaishree\OneDrive\Desktop\DATA SCIENCE\Machine Learning\Project\Bike Price\bike_price_model.pkl')

# app = Flask(__name__)



# @app.route('/')
# def index():
#     return render_template('index.html')

# @app.route('/about')
# def about():
#     return render_template('about.html')

# @app.route('/contact')
# def contact():
#     return render_template('contact.html')

# @app.route('/project')
# def project():
#     return render_template('project.html')

# @app.route('/predict', methods=['GET', 'POST'])
# def predict():

#     if request.method == 'POST':
#         brand_name = request.form['brand_name']
#         owner = int(request.form['owner'])
#         age = int(request.form['age'])
#         power = int(request.form['power'])
#         kms_driven = int(request.form['kms_driven'])

#         brand_dict = {
#             'TVS':1, 'Royal Enfield':2, 'Triumph':3, 'Yamaha':4,
#             'Honda':5, 'Hero':6, 'Bajaj':7, 'Suzuki':8,
#             'Benelli':9, 'KTM':10, 'Mahindra':11, 'Kawasaki':12,
#             'Ducati':13, 'Hyosung':14, 'Harley-Davidson':15, 'Jawa':16,
#             'BMW':17, 'Indian':18, 'Rajdoot':19, 'LML':20,
#             'Yezdi':21, 'MV':22, 'Ideal':23
#         }

#         brand_name = brand_dict.get(brand_name)

#         pred = model.predict([[brand_name, owner, age, power, kms_driven]])

#         print("prediction :- ", pred)

#     return render_template('project.html')


# if __name__ == "__main__":
#     app.run(debug=True)




from flask import Flask, render_template, request
import joblib

# Load Trained Model
model = joblib.load(
    r"C:\Users\Jaishree\OneDrive\Desktop\DATA SCIENCE\Machine Learning\Project\Bike Price\bike_price_model.pkl"
)

app = Flask(__name__)


# ---------------- HOME ---------------- #

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/project')
def project():
    return render_template('project.html')


# ---------------- PREDICTION ---------------- #

@app.route('/predict', methods=['POST'])
def predict():

    try:

        brand_name = request.form['brand_name']
        owner = int(request.form['owner'])
        age = int(request.form['age'])
        power = int(request.form['power'])
        kms_driven = int(request.form['kms_driven'])

        # Brand Encoding
        brand_dict = {
            'TVS': 1,
            'Royal Enfield': 2,
            'Triumph': 3,
            'Yamaha': 4,
            'Honda': 5,
            'Hero': 6,
            'Bajaj': 7,
            'Suzuki': 8,
            'Benelli': 9,
            'KTM': 10,
            'Mahindra': 11,
            'Kawasaki': 12,
            'Ducati': 13,
            'Hyosung': 14,
            'Harley-Davidson': 15,
            'Jawa': 16,
            'BMW': 17,
            'Indian': 18,
            'Rajdoot': 19,
            'LML': 20,
            'Yezdi': 21,
            'MV': 22,
            'Ideal': 23
        }

        # Convert Brand into Number
        brand = brand_dict.get(brand_name)

        if brand is None:
            return render_template(
                'project.html',
                prediction="Invalid Brand Selected"
            )

        # Prediction
        prediction = model.predict(
            [[brand, owner, age, power, kms_driven]]
        )[0]

        prediction = round(prediction, 2)

        return render_template(
            'project.html',
            prediction=prediction
        )

    except Exception as e:

        return render_template(
            'project.html',
            prediction=f"Error : {e}"
        )


# ---------------- MAIN ---------------- #

if __name__ == "__main__":
    app.run(debug=True)