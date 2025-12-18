import requests
from bs4 import BeautifulSoup
def res():
    response=requests.get("https://news.ycombinator.com").text
    st=BeautifulSoup(response, "html.parser")
    title=st.find_all("a")
    title=title[11:-9]
    i=0
    str_sp=[]
    while i <len(title)-1:
        if title[i].get_text()=="":
            i+=1
        str1=f"Title: {title[i].get_text()};"
        while not "comment" in title[i].get_text():
            i+=1
            if i==len(title):
                break
        if i==len(title):
            str1=f"{str1} Comments: 0;"
        else:str1=f"{str1} Comments: {title[i].get_text().replace("comments","").replace("comment","")};"
        i+=1
        str_sp.append(str1)
    return str_sp
if __name__=="__main__":
    for i in res():
        print(i)
