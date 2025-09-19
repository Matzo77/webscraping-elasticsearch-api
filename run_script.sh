#!/bin/bash

##########################################################
# Setting default variables
logtimestamp=$(date +"%Y-%m-%d_%H-%M-%S")

##########################################################
# Setting variables
export SHELL_SCRIPT_NAME='run_script'
export SHELL_SCRIPT_FOLDER=$(pwd)
export LOGDIR=${SHELL_SCRIPT_FOLDER}/log
mkdir -p ${LOGDIR}  # Create log directory if it doesn't exist
export LOG_FILE=${LOGDIR}/${SHELL_SCRIPT_NAME}_${logtimestamp}.log

##########################################################
# Changing directory
cd ${SHELL_SCRIPT_FOLDER}

##########################################################
# Setting log rules
exec > >(tee ${LOG_FILE}) 2>${LOGDIR}/error.log

##########################################################
# Build and start Docker containers (from main folder)
echo "Starting Docker services..."

# Stop existing containers (keep images and volumes)
docker-compose down

# Rebuild containers without cache
docker-compose build --no-cache
RC_BUILD=$?
if [ ${RC_BUILD} != 0 ]; then
    echo "DOCKER COMPOSE BUILD FAILED"
    echo "[ERROR:] RETURN CODE: ${RC_BUILD}"
    exit 1
fi

# Start containers in detached mode
docker-compose up -d
RC_UP=$?
if [ ${RC_UP} != 0 ]; then
    echo "DOCKER COMPOSE UP FAILED"
    echo "[ERROR:] RETURN CODE: ${RC_UP}"
    exit 1
fi

echo "Docker services started successfully."

##########################################################
# Running python scripts in virtual environment
echo "Activating Python virtual environment..."
python3 -m venv sandbox
source sandbox/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo "Starting Python Execution"
echo "Scraping the website...this will take a while..."

# Run fetch_course.py
python3 ${SHELL_SCRIPT_FOLDER}/scripts/fetch_course.py
RC1=$?
if [ ${RC1} != 0 ]; then
    echo "FETCH_COURSE FAILED"
    echo "[ERROR:] RETURN CODE: ${RC1}"
    deactivate
    exit 1
fi

# Run es_insert_items.py only if fetch_course.py succeeded
python3 ${SHELL_SCRIPT_FOLDER}/scripts/es_insert_items.py
RC2=$?
if [ ${RC2} != 0 ]; then
    echo "ES_INSERT_ITEMS FAILED"
    echo "[ERROR:] RETURN CODE: ${RC2}"
    deactivate
    exit 1
fi

echo "SH SCRIPT RAN SUCCESSFULLY"

deactivate
exit 0
