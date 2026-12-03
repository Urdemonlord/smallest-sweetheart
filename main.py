import json,os,re
E=os.getenv
I=E("MAKEFUN_INPUT_DIR","/input");O=E("MAKEFUN_OUTPUT_DIR","/output")
f=os.listdir(I)[0]
c=json.loads(open(I+"/"+f,"rb").read())
n=c["name"];m=c["mood"];s=c["message"]
F=lambda x:re.findall(r"\w+",x)
W=F(s);Q={w.lower()for w in W if len(w)>2}
R=[];L=""
for h in c["history"]:
 if h[:6]=="user: ":
  w=F(h[6:])
  if any(len(x)>2 and x.lower()in Q for x in w):R+=[x for x in w if x[0].isupper()and x not in R]
 else:L=h[11:]
M="hy:yay sd:hug td:nap as:calm ay:vent ed:hype ly:alone bd:game"
w=M.split(m[0]+m[-1]+":")[1].split()[0]
r="Oh %s, %s!"%(n,w)
if R:r+=" I remember %s."%" and ".join(R)
if L and[x.lower()for x in F(r)]==[x.lower()for x in F(L)]:r+=" Again."
open(O+"/"+f[:-2]+"out","w").write(json.dumps({"reply":r,"remember":[*dict.fromkeys(x for x in W if x[0].isupper())]})+"\n")
