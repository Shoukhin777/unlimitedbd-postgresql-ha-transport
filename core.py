# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import socket,ssl,struct
def run(d):
    n=d["negotiation"];v=d["tls_verified"]
    if n not in ("S","N","unreachable","invalid") or type(v) is not bool or v and n!="S":raise ValueError("invalid observation")
    return {"negotiation":n,"tls_verified":v,"transport_ready":n=="S" and v,"database_ready":False}
def probe(host,port,cafile=None):
    host=text(host,253);port=num(port,1,65535)
    if any(ord(c)<=32 for c in host) or "/" in host or "\\" in host:raise ValueError("invalid host")
    n="unreachable"
    try:
        with socket.create_connection((host,port),timeout=5) as s:
            s.settimeout(5);s.sendall(struct.pack("!II",8,80877103));b=s.recv(1)
            if b==b"N":return run({"negotiation":"N","tls_verified":False})
            if b!=b"S":return run({"negotiation":"invalid","tls_verified":False})
            n="S";ctx=ssl.create_default_context(cafile=cafile)
            with ctx.wrap_socket(s,server_hostname=host):return run({"negotiation":"S","tls_verified":True})
    except (OSError,ssl.SSLError):return run({"negotiation":n,"tls_verified":False})
