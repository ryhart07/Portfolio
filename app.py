from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/projects')
def projects():
    return render_template('projects.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/mockup')
def mockup_home():
    return render_template('mockup/home.html')

@app.route('/mockup/projects')
def mockup_projects():
    return render_template('mockup/projects.html')

@app.route('/mockup/contact')
def mockup_contact():
    return render_template('mockup/contact.html')

if __name__ == '__main__':
    app.run(debug=True, port=2007)