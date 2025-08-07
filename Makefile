.PHONY: all run_node run_flask run_dash run_webclient

# Define the 'all' target to run all tasks in sequence
all: run_node run_flask run_dash run_webclient

# Define each individual task
run_node:
	@echo "Starting server.js (Node.js with Express)..."
	node server.js &

run_flask:
	@echo "Starting flask_app.py..."
	python3 slack.py &

run_dash:
	@echo "Starting dash_app.py..."
	python3 dash_app.py &

run_webclient:
	@echo "Starting webclient.py..."
	python3 Slack_Main.py &
