import re
import requests
from bs4 import BeautifulSoup


#Test Cases
list_of_pages = [
    'https://www.ap.org/about/our-people/',
    'https://stackoverflow.com/questions/1368163/is-there-a-standard-domain-for-testing-throwaway-email',
    'https://krispcall.com/phone-numbers/us-phone-number-format/',
    'https://developers.bluesnap.com/reference/test-credit-cards'
]

ssn_regex = r'\d{3}-\d{2}-\d{4}'
phone_number_regex = r'(?:\d{3}(?:-|\.)){2}\d{4}'
credit_card_number_regex = r'(?:\d{4}-){3}\d{4}'
email_regex = r'[-\w\.]+@(?:[\w-]+\.)+[\w-]{2,4}'

list_of_regex = [
    ssn_regex,
    phone_number_regex,
    credit_card_number_regex,
    email_regex
]


def search_PII(page_html):
    """
    Look for instances of possible PII in the given html page
    :param page_html: the html for the page we want to search
    :return: list of instances of possible PII
    """
    pii_instances = []

    for regex in list_of_regex:
        result = re.findall(regex, page_html)
        pii_instances.extend(result)

    return pii_instances


def get_html_for_page(page_url):
    """
    Get the html for the page at the given url.
    :param page_url: The url of the page for which
    :return:
    """
    return requests.get(page_url).text


list_of_risky_tag_types = ['iframe', 'input', 'form']


def search_risky_elements(html_for_page):
    """
    Search for potentially risky html elements in the page
    :param html_for_page: the html of the page we want to search
    :return: a list of elements we deem "risky"
    """
    risky_elements = []
    soup = BeautifulSoup(html_for_page, "html.parser")
    for tag_type in list_of_risky_tag_types:
        elements = soup.find_all(tag_type)
        risky_elements.extend(elements)
    return risky_elements



def main():
    # Get the html for the pages we want to scrape
    discoveries_by_page_url = {}
    for page_url in list_of_pages:
        html_for_page = get_html_for_page(page_url)
        pii_instances = search_PII(html_for_page)
        risky_elements = search_risky_elements(html_for_page)
        discoveries_by_page_url[page_url] = {"pii_instances": pii_instances, "risky_elements": risky_elements}

    with open('./output.txt', 'w') as file:
        for page_url, discoveries in discoveries_by_page_url.items():
            file.write(f"Page URL: {page_url}\n")
            file.write(f"Possible PII: {discoveries["pii_instances"]}\n")
            file.write(f"Risky Elements: {discoveries["risky_elements"]}\n\n")

main()

