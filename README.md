## Goal

This project demonstrates the use of FastAPI to build an API for querying an Elasticsearch database. The Elasticsearch database is populated with data from web scraping using BeautifulSoup4.

## Project Structure

```bash
├── README.md
├── backend_api
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── data
│   ├── output.csv
├── docker-compose.yaml
├── requirements.txt
├── scripts
│   ├── es_insert_items.py
│   ├── fetch_course.py
│   └── notebook_local_dev.ipynb
├── ubuntu_sys_init.sh
└── run_script.sh
```

## Instructions:

- run **ubuntu_sys_init.sh:** to install the prerequisite packages.
- run **run_script.sh** to build the docker containers, and run the python scripts.
  - The `fetch_course.py` extracts course titles, tags, authors, course_date, course_link and first 4 paragraphs for each article from https://hackr.io/blog/tag/courses website.
  - The `es_insert_items.py` should implement functions: `create_index(index_name)`: Checks if the specified Elasticsearch index exists. If not, it creates the index and prints a message. `insert_data(index_name, csv_file_path)`: Reads data from a CSV file specified by csv_file_path and inserts each row as a document into the Elasticsearch index specified by index_name.
- after running run_script.sh, you can find the csv file in data/output.csv
- **backend_api/:** FastAPI application folder.
  - `main.py`: FastAPI application file with API routes for querying Elasticsearch. 
  - `Dockerfile`: Dockerfile to build custom Docker image and install FastAPI from a base Python image. The `fastapi-app` container will be built on top of this image
  - `requirements.txt`: dependency package by the Docker image
- **docker-compose.yml:** Docker Compose file for setting up FastAPI, Elasticsearch and Kibana containers.

Test the API endpoint
use this example format for your query: `http://localhost:8000/search/courses?query=php`

The `http://localhost:8000/docs` provides an out-of-box doc webpage.