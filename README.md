Dev Assessment – Webhook Receiver

This repository contains a Flask-based GitHub webhook receiver built for the Techstax assignment.

The application receives GitHub webhook events and stores them in MongoDB Atlas.

SETUP

1.Create virtual environment

python -m venv venv

Activate it:

Windows:
venv\Scripts\activate

Linux / macOS:
source venv/bin/activate

2.Install dependencies

pip install -r requirements.txt

3.Configure MongoDB

Create a .env file in the project root and add:

MONGO_URI=mongodb+srv://<username>:<password>@cluster0.mongodb.net/?retryWrites=true&w=majority

Note: .env is ignored and not pushed to GitHub.

4.Run the application

python run.py

Server runs on:
http://127.0.0.1:5000

Webhook Endpoint

POST /webhook/receiver

Description

• Receives GitHub webhook events
• Stores event type, payload, and timestamp in MongoDB
• Webhook exposed using ngrok
• Supports push and pull_request events (merge included)

Repositories

• action-repo: Dummy repo to trigger GitHub webhooks
• webhook-repo: Flask webhook receiver with MongoDB integration