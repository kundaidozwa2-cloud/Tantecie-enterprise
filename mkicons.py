import zlib,struct
def png(n):
    rows=[]
    for y in range(n):
        r=bytearray()
        for x in range(n):
            fx,fy=x/n,y/n
            t=(0.25<=fx<=0.75 and 0.25<=fy<=0.40) or (0.43<=fx<=0.57 and 0.25<=fy<=0.78)
            r+=bytes((255,255,255) if t else (124,58,237))
        rows.append(b'\x00'+bytes(r))
    def ch(t,d):
        c=struct.pack('>I',len(d))+t+d
        return c+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    return b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',n,n,8,2,0,0,0))+ch(b'IDAT',zlib.compress(b''.join(rows)))+ch(b'IEND',b'')
for n in (192,512):
    open('icon-%d.png'%n,'wb').write(png(n))
