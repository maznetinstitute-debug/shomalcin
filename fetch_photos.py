import json, pathlib, urllib.request, urllib.parse, time, re
A=pathlib.Path('app/src/main/assets'); f=A/'catalog.js'; s=f.read_text(); data=json.loads(s[s.index('['):s.rindex(']')+1]); out=A/'food-photos'; out.mkdir(exist_ok=True); credits=[]
def get(url):
 req=urllib.request.Request(url,headers={'User-Agent':'ShomalChinDemo/1.0 (food catalog prototype; Wikimedia Commons)'}); return urllib.request.urlopen(req,timeout=25).read()
for item in data:
 try:
  name=item['name']; q=urllib.parse.urlencode({'action':'query','generator':'search','gsrsearch':name+' filetype:bitmap','gsrnamespace':6,'gsrlimit':5,'prop':'imageinfo','iiprop':'url|extmetadata','iiurlwidth':640,'format':'json'}); obj=json.loads(get('https://commons.wikimedia.org/w/api.php?'+q)); pages=obj.get('query',{}).get('pages',{}); candidates=sorted(pages.values(),key=lambda x:x.get('index',999)); chosen=None
  for page in candidates:
   info=page.get('imageinfo',[{}])[0]; meta=info.get('extmetadata',{}); lic=meta.get('LicenseShortName',{}).get('value',''); mime=info.get('thumburl','');
   if lic.startswith(('CC BY','CC0','Public domain')) and mime and not any(x in lic for x in ['NC','ND']): chosen=(page,info,meta,lic); break
  if chosen:
   page,info,meta,lic=chosen; raw=get(info['thumburl']); ext='.png' if raw[:4]==b'\x89PNG' else '.jpg'; dest=out/(str(item['id'])+ext); dest.write_bytes(raw); item['localPhoto']='food-photos/'+dest.name; credits.append({'id':item['id'],'name':name,'file':page['title'],'source':info.get('descriptionurl',''),'license':lic,'artist':meta.get('Artist',{}).get('value',''),'license_url':meta.get('LicenseUrl',{}).get('value','')})
 except Exception as e: print('photo',item['id'],str(e)[:120])
 time.sleep(0.15)
f.write_text('const catalog='+json.dumps(data,ensure_ascii=False)+';'); (A/'photo-credits.json').write_text(json.dumps(credits,ensure_ascii=False,indent=2)); print('Downloaded',len(credits),'of',len(data))
