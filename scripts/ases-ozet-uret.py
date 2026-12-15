import re,sys,zipfile,os,shutil
tpl,out=sys.argv[1],sys.argv[2]
X=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
TR_TITLE="KALSİYUM OKSİT VE AMORF SİLİKANIN DÜŞÜK SICAKLIKTA TEPKİMESİYLE DOĞRUDAN KALSİYUM SİLİKAT HİDRAT SENTEZİ"
EN_TITLE="DIRECT SYNTHESIS OF CALCIUM SILICATE HYDRATE THROUGH THE REACTION OF CALCIUM OXIDE AND AMORPHOUS SILICA UNDER MILD CONDITIONS"
AUTH=["Barış BASMACI","Müge SARI YILMAZ","Nevin KARAMAHMUT MERMER"]
TR_AFF=["Yüksek Lisans Öğrencisi, Yıldız Teknik Üniversitesi, Fen Bilimleri Enstitüsü, Kimya Mühendisliği, barisbasmaci@gmail.com, ORCID: 0009-0007-6932-1581",
"Prof. Dr., Yıldız Teknik Üniversitesi, Kimya-Metalurji Fakültesi, Kimya Mühendisliği, mugesari@yildiz.edu.tr, ORCID: 0000-0003-0441-7586",
"Dr., Ar-Ge Baş Mühendisi, Kalekim, Kimya Mühendisliği, nevinmermer@kale.com.tr, ORCID: 0000-0001-6645-4724"]
EN_AFF=["MSc Student, Yıldız Technical University, Graduate School of Science and Engineering, Chemical Engineering, barisbasmaci@gmail.com, ORCID: 0009-0007-6932-1581",
"Prof. Dr., Yıldız Technical University, Faculty of Chemical and Metallurgical Engineering, Chemical Engineering, mugesari@yildiz.edu.tr, ORCID: 0000-0003-0441-7586",
"Dr., R&D Chief Engineer, Kalekim, Chemical Engineering, nevinmermer@kale.com.tr, ORCID: 0000-0001-6645-4724"]
def sec(md,h):
    b=md.split(h)[1]; return b.split('**')[0].strip(), b.split(':**')[1].strip().splitlines()[0].strip()
md=open(sys.argv[3],encoding='utf8').read()
EN_ABS,EN_KW=sec(md,'# Abstract'); TR_ABS,TR_KW=sec(md,'# Özet')
TR_FUND="Bu çalışma, birinci yazarın Yıldız Teknik Üniversitesi Fen Bilimleri Enstitüsünde yürütülen yüksek lisans tezinden üretilmiş olup Yıldız Teknik Üniversitesi Bilimsel Araştırma Projeleri Koordinatörlüğü tarafından FYL-2026-7646 numaralı proje kapsamında desteklenmektedir."
EN_FUND="This study is derived from the first author’s master’s thesis at Yıldız Technical University, Graduate School of Science and Engineering, and is supported by the Yıldız Technical University Scientific Research Projects Coordination Unit under project no. FYL-2026-7646."
w=out+'.d'; shutil.rmtree(w,ignore_errors=True); shutil.copytree(tpl,w)
p=os.path.join(w,'word/document.xml'); d=open(p,encoding='utf8').read()
i=d.find('<w:body>')+8; head,b=d[:i],d[i:]
ps=re.findall(r'<w:p[ >].*?</w:p>',b,flags=re.S); sect=b[b.rfind('<w:sectPr'):]
ppr=lambda q:re.search(r'<w:pPr>.*?</w:pPr>',q,flags=re.S).group(0)
def rprs(q): return [re.search(r'<w:rPr>.*?</w:rPr>',r,flags=re.S).group(0) for r in re.findall(r'<w:r [^>]*>.*?</w:r>',q,flags=re.S) if '<w:t' in r]
def run(rpr,t,sup=False,it=False):
    if sup:
        rpr=rpr.replace('w:val="baseline"','w:val="superscript"')
        if 'superscript' not in rpr: rpr=rpr.replace('</w:rPr>','<w:vertAlign w:val="superscript"/></w:rPr>')
    if it: rpr=rpr.replace('<w:i w:val="0"/>','').replace('</w:rPr>','<w:i w:val="1"/></w:rPr>')
    return '<w:r>'+rpr+'<w:t xml:space="preserve">'+X(t)+'</w:t></w:r>'
def para(pp,body,brk=False):
    pp=re.sub(r'<w:spacing [^>]*/>','<w:spacing w:after="120" w:before="120" w:line="240" w:lineRule="auto"/>',pp,count=1)
    if brk: pp=pp.replace('<w:pageBreakBefore w:val="0"/>','<w:pageBreakBefore w:val="1"/>')
    else: pp=pp.replace('<w:pageBreakBefore w:val="1"/>','<w:pageBreakBefore w:val="0"/>').replace('<w:pageBreakBefore/>','')
    return '<w:p>'+pp+body+'</w:p>'
def block(t,a,f,h,ab,k,title,affs,head,abs_,kwl,kw,fund,brk=False):
    o=[para(ppr(ps[t]),run(rprs(ps[t])[0],title),brk)]
    R=rprs(ps[a])[0]; body=''
    for n,nm in enumerate(AUTH):
        if n: body+=run(R,', ')
        body+=run(R,nm)+run(R,str(n+1),sup=True)
    o.append(para(ppr(ps[a]),body))
    Rf=rprs(ps[f])[0]
    for n,x in enumerate(affs): o.append(para(ppr(ps[f]),run(Rf,str(n+1),sup=True)+run(Rf,x)))
    o.append(para(ppr(ps[h]),run(rprs(ps[h])[0],head)))
    Rb=rprs(ps[ab])[0]; o.append(para(ppr(ps[ab]),run(Rb,abs_)))
    Rk=rprs(ps[k]); o.append(para(ppr(ps[k]),run(Rk[0],kwl)+run(Rk[1],kw)))
    o.append(para(ppr(ps[ab]),run(Rb,fund,it=True)))
    return o
EN_ONLY=len(sys.argv)>4 and sys.argv[4]=='en'  # 4. argüman 'en' ise yalnızca İngilizce özet
P=[] if EN_ONLY else block(0,2,4,7,8,10,TR_TITLE,TR_AFF,"Özet",TR_ABS,"Anahtar kelimeler: ",TR_KW,TR_FUND)
P+=block(34,36,38,41,42,44,EN_TITLE,EN_AFF,"Abstract",EN_ABS,"Keywords: ",EN_KW,EN_FUND,brk=not EN_ONLY)
open(p,'w',encoding='utf8').write(head+''.join(P)+sect)
if os.path.exists(out): os.remove(out)
z=zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED)
names=['[Content_Types].xml']+sorted(os.path.relpath(os.path.join(a_,x),w) for a_,_,c in os.walk(w) for x in c if x!='[Content_Types].xml')
for n in names: z.write(os.path.join(w,n),n)
z.close(); print('TR',len(TR_ABS.split()),'EN',len(EN_ABS.split()),'kw',len(TR_KW.split(',')),len(EN_KW.split(',')))
