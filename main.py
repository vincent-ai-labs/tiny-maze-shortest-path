from glob import*
p=glob('/input/*')[0];a=iter(open(p).read().split()[1:]);W=open('/output/'+p[7:-2]+'out','w').write
for r in map(int,a):
 w=int(next(a))+1;g='#'*w+'#'.join(map(next,[a]*r))+'#'*w;f={g.find('S')};v=f;e={g.find('E')};d=0
 while f and e-f:f={x+d for x in f for d in(1,-1,w,-w)if g[x+d]!='#'}-v;v|=f;d+=1
 W(f'{d*(e<=f)or-1}\n')