from glob import*
f,=glob('/input/*')
t=iter(open(f).read().split()[1:]);o=''
for R in t:
 W=-~int(next(t));g='#'*W+'#'.join(map(next,[t]*int(R)))+'#'*W;e=g.find('E');v=q={g.find('S')};d=0
 while(e in q)<bool(q):q={p+y for p in q for y in(1,-1,W,-W)if'#'!=g[p+y]}-v;v|=q;d+=1
 o+=f'{d*(e in q)or-1}\n'
open('/output/'+f[7:-2]+'out','w').write(o)
