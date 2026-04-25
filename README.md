# AlphaLabLite

AlphaLabLite is a scripting engine for running time-series trading strategies. You write a simple script that fetches price data and applies transformations, it executes the strategy, and you can query the results by variable name either through the command line or a REST API.

### What it does

You write a small script where each line assigns a name to the result of a transformation. For example, you fetch a price series, apply a moving average to it, then detect when one line crosses another, and finally simulate a portfolio based on those signals. Every line builds on the previous ones.

Once the script runs, the engine saves all the variables and gives you back a unique ID. You use that ID later to retrieve whichever variables you care about.

You can do all of this from the command line or by sending HTTP requests to the REST API.

### Installation

Make sure you have Python installed, then install the dependencies by running `pip install -r requirements.txt` in the project folder.

### Using the CLI

To run a script, open a terminal in the project folder and run `python cli.py execute`. The program will wait for you to type your script. When you are done, press Ctrl+Z followed by Enter to signal the end of input. The engine will run the script and print a script ID that you will need for the next step.

To retrieve results, run `python cli.py view` followed by `--id` and the script ID you received, then list the variable names you want to see. For example, if you want to see the price series and the final portfolio result, you would pass those two names. Each variable will be printed as a list of numeric values.

### Using the REST API

Start the server by running `uvicorn api:app --host 0.0.0.0 --port 8000` in the project folder. The server will be available at `http://127.0.0.1:8000`.

The easiest way to try the API is to open `http://127.0.0.1:8000/docs` in your browser. This gives you a visual interface where you can send requests and see responses without writing any code.

There are two endpoints. The first one accepts a POST request to `/execute` with your script in the request body as a JSON field called `script`. It returns a message confirming success and the script ID. The second one accepts a GET request to `/view/{id}` where you pass one or more variable names as query parameters called `items`. It returns the values for each variable you asked for.

If your script has a syntax error or references a variable that does not exist, the API returns a 400 response with a message explaining what went wrong. If the script ID is not found, it returns a 404.

### Transformations

Fetch loads a named price series from the built-in data file. You pass the dataset name and it gives you back a list of prices.

SimpleMovingAverage takes a window size and a price series and returns the rolling average. The first values will be NaN until the window is filled.

ExponentialMovingAverage takes an alpha between 0 and 1 and a price series. A higher alpha means the average reacts faster to recent prices.

RateOfChange takes a period and a price series and returns how much the price changed compared to that many bars ago, as a decimal.

CrossAbove takes two series and returns 1.0 on any bar where the first series crosses above the second, and 0.0 everywhere else.

ConstantSeries takes a number and any series, and returns a flat series of that number with the same length. This is useful when you need a zero baseline to compare against.

PortfolioSimulation takes a starting balance and three series entry signals, exit signals, and prices. It simulates buying when entry is 1.0 and selling when exit is 1.0, and returns the portfolio value over time.

### Project structure

The data folder holds the price CSV file that Fetch reads from, and the store file where executed script results are saved.

The transformations folder has one file per transformation. Each one is a pure function no file access, no network calls, just math.

The parser folder contains the code that reads a script string and turns it into a structured list of statements.

The storage folder handles reading and writing results to the JSON store file, including file locking to prevent corruption.

The engine folder is where everything comes together. It calls the parser, validates the statements, runs each transformation in order, and saves the results.

cli.py is the command-line interface and api.py is the REST API. Both of them just call into the engine and format the output.
