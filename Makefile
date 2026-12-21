# Variables (Change main.py if your entry file has a different name)
PYTHON = python
MAIN = main.py
# Run the whole project (Default when you just type 'make')
TEST = test*.py
run:
		$(PYTHON) $(MAIN)
#Run all testcase files
test:
		$(PYTHON) -m unittest discover -p $(TEST)
#Install project dependencies
install:
		pip install -r requirements.txt
# Clean up Python cache folders (Windows PowerShell/CMD compatible)
clean:
		if exist __pycache__ rmdir /s /q __pycache__
		
