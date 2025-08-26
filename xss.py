# app_secure.py
from flask import Flask, request, escape

app = Flask(__name__)

@app.route('/')
def index():
    return '''
        <h1>Search Page (Secure)</h1>
        <form action="/search" method="get">
            <input type="text" name="q" placeholder="Enter your search query">
            <input type="submit" value="Search">
        </form>
    '''

@app.route('/search')
def search():
    # Retrieve the search query directly from the URL parameters
    search_query = request.args.get('q', '')

    # This is the secure part: the user input is escaped using Flask's `escape` function
    # to convert special HTML characters into their harmless entity codes.
    escaped_query = escape(search_query)

    # Now, the escaped input is rendered safely into the HTML response.
    return f'''
        <h1>Search Results (Secure)</h1>
        <p>You searched for: {escaped_query}</p>
        <p>This search page is secure. The script was escaped and not executed.</p>
    '''

if __name__ == '__main__':
    app.run(debug=True)
