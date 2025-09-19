from urllib.request import urlopen
from bs4 import BeautifulSoup
import requests, csv, time
from random import randint
import os

# -------------------------
# 1. Setup CSV output
# -------------------------
output_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "output.csv")
csv_header = [
    "course_title",
    "course_tag",
    "author",
    "course_date",
    "course_link",
    "article_content_first_4_graph",
]

def write_csv_header(file_path,csv_header):
    with open(file_path, mode='w', newline='', encoding='utf-8') as csv_file:
        csv_writer = csv.writer(csv_file, delimiter=',')
        csv_writer.writerow(csv_header)

def write_to_csv(file_path,*args):
    with open(file_path, mode='a', newline='', encoding='utf-8') as csv_file:
        csv_writer = csv.writer(csv_file, delimiter=',')
        csv_writer.writerow(args)

# -------------------------
# 2. Scrape single course
# -------------------------
def get_single_course_info(course_url):
    time.sleep(randint(2, 4))
    response = requests.get(course_url)
    if response.status_code == 200:
        course_content = BeautifulSoup(response.text, 'lxml')

        author_tag = course_content.find("a", {"class":"align-middle inline-block text-hackr-blue text-p16 font-medium"})
        author = author_tag.get_text().strip() if author_tag else ""

        course_date_tags = course_content.find_all("span", {"class":"align-middle inline-block text-hackr-black text-p16 font-medium"})
        course_date = ""
        for course_date_tag in course_date_tags:
            text = course_date_tag.get_text().strip()
            if text != "|":
                course_date = text
                break

        article_content_tag = course_content.find("article",{"class":"article-content"})
        article_paragraphs = [p.get_text().strip() for p in article_content_tag.find_all("p")[:4]] if article_content_tag else []
        article_content_first_4_graph = " ".join(article_paragraphs)

        return author, course_date, article_content_first_4_graph
    else:
        return "", "", ""

# -------------------------
# 3. Pagination loop
# -------------------------
write_csv_header(output_file_path, csv_header)
page = 1
base_url = "https://hackr.io/blog/tag/courses?page={}"

while True:
    print(f"Scraping page {page}...")
    url = base_url.format(page)
    response = requests.get(url)
    if response.status_code != 200:
        print(f"Stopping at page {page}, page does not exist.")
        break

    soup_data = BeautifulSoup(response.text, 'lxml')
    course_cards = soup_data.find_all("article", {"class":"card-carousel border border-grey-3 w-[280px] mx-auto"})
    if not course_cards:
        print(f"No courses found on page {page}, stopping.")
        break

    for course_card in course_cards:
        # Tags
        tags = course_card.select("div.px-16.pt-16.pb-\\[10px\\].border-t.border-grey-3.flex.flex-wrap.text-grey-1 a")
        tag_texts = " / ".join([tag.get_text().strip() for tag in tags])

        # Title and link
        title_tag = course_card.select("h5.text-h5.mb-16.flex-1 a")
        course_title = title_tag[0].get_text().strip() if title_tag else ""
        course_link = title_tag[0].attrs.get("href", None) if title_tag else None

        # Single course info
        author, course_date, article_content_first_4_graph = get_single_course_info(course_url=course_link) if course_link else ("", "", "")

        # Write to CSV
        write_to_csv(output_file_path, course_title, tag_texts, author, course_date, course_link, article_content_first_4_graph)

    page += 1
    time.sleep(randint(1, 3)) 
