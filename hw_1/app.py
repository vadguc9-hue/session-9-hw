from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # Passing a simple variable
    return render_template('home.html', name="Vadim" , status ='Online & Learning')

@app.route('/about')
def about():
    # Passing a dictionary with multiple pieces of info
    my_info = {
        "goal": "Mastering Python and Web Development",
        "bio": "I am a student currently exploring the world of backend development. I enjoy solving complex problems, from trigonometry identities to debugging Flask routes!",
        "location": "Working from my PC"
    }
    return render_template('about.html', info=my_info)

@app.route('/hobbies')
def hobbies():
    # Passing a list of dictionaries for the grid layout
    hobbies_list = [
        {"title": "Coding", "desc": "Building apps and learning new frameworks.", "icon": "💻"},
        {"title": "Trigonometry", "desc": "Exploring angles, sines, and cosines.", "icon": "📐"},
        {"title": "Gaming", "desc": "Playing strategy games and relaxing.", "icon": "🎮"}
    ]
    return render_template('hobbies.html', hobbies=hobbies_list)

if __name__ == '__main__':
    app.run(debug=True)