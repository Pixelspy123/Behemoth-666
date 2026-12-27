import math, time, sys, shutil

V = [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]
F = [(0,3,2,1),(4,5,6,7),(0,1,5,4),(2,3,7,6),(0,4,7,3),(1,2,6,5)]
E = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
PALETTE = [(203,166,247),(245,194,231),(137,180,250),(148,226,213),(166,227,161),(249,226,175)]
DENSITY = " .,:;irsXA253hMHGS#9B&@"

def rotate(p,a,b,c):
    x,y,z=p
    y,z=y*math.cos(a)-z*math.sin(a),y*math.sin(a)+z*math.cos(a)
    x,z=x*math.cos(b)+z*math.sin(b),-x*math.sin(b)+z*math.cos(b)
    x,y=x*math.cos(c)-y*math.sin(c),x*math.sin(c)+y*math.cos(c)
    return x,y,z

def project(p,cx,cy,s):
    x,y,z=p
    d=4/(5-z)
    return cx+x*d*s,cy-y*d*s*.5,z

def edge(a,b,p):
    return (p[0]-a[0])*(b[1]-a[1])-(p[1]-a[1])*(b[0]-a[0])

def triangle(canvas,zbuf,pts,col,light):
    h,w=len(canvas),len(canvas[0])
    a,b,c=pts
    area=edge(a,b,c)
    if abs(area)<0.00001: return
    x0=max(0,int(min(a[0],b[0],c[0])))
    x1=min(w-1,int(max(a[0],b[0],c[0])+1))
    y0=max(0,int(min(a[1],b[1],c[1])))
    y1=min(h-1,int(max(a[1],b[1],c[1])+1))
    shade=DENSITY[min(len(DENSITY)-1,int(light*(len(DENSITY)-1)))]
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            p=(x+.5,y+.5)
            wa=edge(b,c,p)/area
            wb=edge(c,a,p)/area
            wc=1-wa-wb
            if min(wa,wb,wc)>=-0.0001:
                z=wa*a[2]+wb*b[2]+wc*c[2]
                if z>zbuf[y][x]:
                    zbuf[y][x]=z
                    canvas[y][x]=(shade,col)

def line(a,b):
    n=max(int(abs(b[0]-a[0])),int(abs(b[1]-a[1])),1)
    return [(round(a[0]+(b[0]-a[0])*i/n),round(a[1]+(b[1]-a[1])*i/n)) for i in range(n+1)]

def ansi(col):
    return f"\033[38;2;{col[0]};{col[1]};{col[2]}m"

try:
    sys.stdout.write("\033[?25l\033[2J")
    t=0.0
    while True:
        cols,rows=shutil.get_terminal_size((100,32))
        w=max(20,cols)
        h=max(10,rows-1)
        cx,cy=w/2,h/2
        scale=min(w*.34,h*1.15)
        transformed=[rotate(v,t,t*.8,t*.55) for v in V]
        pts=[project(v,cx,cy,scale) for v in transformed]
        canvas=[[(" ",(0,0,0)) for _ in range(w)] for _ in range(h)]
        zbuf=[[-999.0]*w for _ in range(h)]
        lightdir=(-.4,.7,.8)
        for fi,face in enumerate(F):
            p=[transformed[i] for i in face]
            u=tuple(p[1][j]-p[0][j] for j in range(3))
            v=tuple(p[2][j]-p[0][j] for j in range(3))
            normal=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
            length=math.sqrt(sum(q*q for q in normal)) or 1
            normal=tuple(q/length for q in normal)
            illumination=max(.12,min(1.0,.25+.75*max(0,sum(normal[j]*lightdir[j] for j in range(3)))))
            base=PALETTE[fi]
            col=tuple(int(q*illumination) for q in base)
            triangle(canvas,zbuf,[pts[i] for i in (face[0],face[1],face[2])],col,illumination)
            triangle(canvas,zbuf,[pts[i] for i in (face[0],face[2],face[3])],col,illumination)
        for ei,(a,b) in enumerate(E):
            col=PALETTE[ei%len(PALETTE)]
            for x,y in line(pts[a],pts[b]):
                if 0<=x<w and 0<=y<h:
                    canvas[y][x]=("#",col)
        for i,(x,y,z) in enumerate(pts):
            x,y=round(x),round(y)
            if 0<=x<w and 0<=y<h:
                canvas[y][x]=("O",PALETTE[i%len(PALETTE)])
        output=["\033[H"]
        for row in canvas:
            last=None
            for char,col in row:
                if col!=last:
                    output.append(ansi(col))
                    last=col
                output.append(char)
            output.append("\033[0m\n")
        sys.stdout.write("".join(output))
        sys.stdout.flush()
        t+=.025
        time.sleep(1/30)
except KeyboardInterrupt:
    pass
finally:
    sys.stdout.write("\033[0m\033[?25h\033[2J\033[H")
    sys.stdout.flush()
