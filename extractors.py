import re

test_string="""RegExr was created by gskinner.com.
<a href="google">
Edit the Expression & Text to see matches. Roll $345.688 over matches or the expression for details.#ILoveJesus PCRE & JavaScript flavors of RegEx are supported. Validate your expression with Tests mode.
<img src="https://unsplash.com"/>
The side bar includes a Cheatsheet,Michelle@gmail.co,ore.ola@yahoo.com, Ogo@gmail.c full Reference, and Help. You can also Save & Share with the Community and view patterns you create or favorite in My Patterns.
$100
Explore results with the Tools below. Replace,https://meet.google.com/landing?authuser=0 & List,https://regexr.com/ output custom results. Details lists capture groups. Explain describes your expression in plain English.
#ALUisAJoke
"""
def extract_emails(text:str) -> list[str]:
    """
    Extract emails from provided text.
    """
    email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b')
    return email_pattern.findall(text)

def extract_urls(text: str) -> list[str]:
    """
    Basic URL pattern (http or https), will match query strings too
    """
    url_pattern = re.compile(r'https?://[^\s/$.?#].[^\s]*')
    return url_pattern.findall(text)

def extract_hash_tags(text:str) -> list[str]:
    """
    Extracts hash tags(#<any>) from given text
    """
    hash_pattern=re.compile(r'#\w+')
    return hash_pattern.findall(text)

def extract_currency(text: str) -> list[str]:
    """
    USD amounts with $, optional commas, optional cents
    """
    currency_pattern = re.compile(r'\$\d{1,3}(?:,\d{3})*(?:\.\d{1,})?')
    return currency_pattern.findall(text)

def extra_html_tags(text:str) -> list[str]:
    """
    Extracts HTML tags from the given text string.
    It only matches the opening tag eg. <h1>, <img >
    """
    html_tags_pattern= re.compile(r'<[^>]+>')
    return html_tags_pattern.findall(text)

def prettify(items:list,title:str):
    print(f"++++++++++++++++++\n{title}\n++++++++++++++++++")
    for item in items:
        print(f"~ {item}")
    print("++++++++++++++++++")


if __name__ =="__main__":
    prettify(extract_emails(test_string),"Emails")
    prettify(extra_html_tags(test_string),"Html Tags")
    prettify(extract_currency(test_string),"Currency")
    prettify(extract_hash_tags(test_string),"Hash Tags")
    prettify(extract_urls(test_string),"URLs")