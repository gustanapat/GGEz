import json,glob,sys
import os
HERE=os.path.dirname(os.path.abspath(__file__)); S=HERE; OUT=os.path.dirname(HERE)
data=[json.load(open(f,encoding="utf-8")) for f in sorted(glob.glob(S+"/lesson/c*.json"))]
t=open(S+"/template.html",encoding="utf-8").read()
open(OUT+"/index.html","w",encoding="utf-8").write(t.replace("__DATA__",json.dumps(data,ensure_ascii=False)))
print("ok")
