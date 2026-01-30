# Flask application
from flask import Flask

# Set app variable
app = Flask(__name__)
# @app.route is the decorator that tells Flask which URL should trigger my function hello

@app.route('/')
def hello():
    return '''
    <h1>Home Page</h1>
    <a href="/about"><button>Go to About</button></a>
    <a href="/hello/friend"><button>Say Hello</button></a>
    '''
    
@app.route('/about')
def about():
    return '''
    <h1>About Page</h1>
    <p>This is my Flask app running (hopefully)</p>
    <a href="/"><button>Back to home?</button></a>
    '''

@app.route('/hello/<name>')
def greet(name):
    return f'''
    <h1>Hello, {name}!</h1>
    <a href="/"><button>Back to home?</button></a>
    '''
    


if __name__ == '__main__': # Only runs when executed directly
    app.run(host='0.0.0.0', port=5000, debug=True)





