"""Hilfsfunktionen fuer neue Orte (im Hauptordner ausfuehren). Braucht numpy und scipy."""
import json,hashlib,urllib.parse as U,numpy as np
from scipy.interpolate import RBFInterpolator

def pixel(lat,lon):
    """Koordinaten -> Position auf paris.jpg."""
    d=json.load(open('data.json'))
    A=[r[:4] for r in d['a']]+[[p['lat'],p['lon'],p['x'],p['y']] for p in d['p'] if not p.get('z')]
    A=np.array(list({(round(a,4),round(b,4)):[a,b,x,y] for a,b,x,y in A}.values()),float)
    f=lambda q:np.c_[(q[:,1]-2.33)*73.2,(q[:,0]-48.86)*111.2]
    rb=RBFInterpolator(f(A[:,:2]),A[:,2:],kernel='thin_plate_spline',smoothing=0.5,degree=1)
    x,y=rb(f(np.array([[lat,lon]])))[0]
    return round(float(x)),round(float(y))

def foto(datei):
    """Wikimedia-Dateiname -> (Bild-URL 500px, Dateiseite)."""
    n=datei.replace(' ','_');h=hashlib.md5(n.encode()).hexdigest();q=U.quote(n,safe="(),-._!'")
    return (f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/500px-{q}',
            f'https://commons.wikimedia.org/wiki/File:{q}')
