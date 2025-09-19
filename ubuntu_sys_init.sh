#!/bin/bash

##########################################################
# Update and upgrade system packages (requires sudo)
echo "Updating system packages..."
sudo apt update -y
sudo apt upgrade -y

##########################################################
# Install Python, pip, Docker, and docker-compose (requires sudo)
echo "Installing required packages..."
sudo apt install -y python3 python3-pip python3-venv docker.io docker-compose

##########################################################
# Create a virtual environment named "sandbox" (no sudo needed)
if [ ! -d "sandbox" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv sandbox
fi

##########################################################
# Activate the virtual environment and install Python packages
echo "Activating virtual environment and installing Python requirements..."
source sandbox/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
deactivate
echo "Setup complete."
