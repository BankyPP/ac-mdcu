import re,json
def rots(h):
    s=re.split(r'Repeat|≈|UPDATED',h)[0].split('rotate',1)[1]
    out=[];cur=None
    for tok in re.finditer(r'(\d{3}-\d{3}|(?<![#\d])\d{3}(?!\d))|(Part \d+ )?#(\w+)|\(([^)]*)\)',s):
        if tok[1]: cur=tok[1]
        elif tok[3]: out.append((cur,(tok[2] or '')+tok[3]))
        elif tok[4]: out.append((cur,'('+tok[4]+')'))
    return out
