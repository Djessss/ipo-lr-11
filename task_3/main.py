import task_2.main as text
import json
sp_ls=[]
for i in text.res():
    sp={}
    sp["Title"]=i[6:i.index(";")]
    sp["Comments"]=int(i[i.index(";")+11:-1].strip())
    sp_ls.append(sp)
with open('data.json', "w", encoding="utf-8") as f:
        json.dump(sp_ls, f, indent=4, ensure_ascii=False)
