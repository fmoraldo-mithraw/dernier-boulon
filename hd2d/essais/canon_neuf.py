import numpy as np, canon
KS,KC=.4330127,.9013878
U=[(.5,-.866),(1,0),(.5,.866),(-.5,.866),(-1,0),(-.5,-.866)]
def tip(L,sgn):      # le bout le plus avance de l'eclair, de profil, par rapport au pied, sur l'image ou il est le plus fort
    n=[int(canon.HOT[q[0]].sum()) for q in L]; k=max(range(len(L)),key=lambda k:n[k])
    if n[k]-min(n)<8: return None
    px,cx,cy=L[k]; ys,xs=np.nonzero(canon.HOT[px]); X=(xs+cx)*sgn; Y=ys+cy; ok=Y<-.3*px.shape[0]
    if not ok.any(): return None
    X,Y=X[ok],Y[ok]; i=X.argmax(); w=px.shape[1]; c=(X[i]*sgn-cx)/w; return X[i],Y[i],(c if sgn>0 else 1-c)>.75
def gun(R):
    a,b=tip(R[1],1),tip(R[4],-1)
    sure=(a and a[2]) or (b and b[2])      # au bord avant du dessin : c'est bien le canon
    if a and not (a[2] if sure else a[0]>=12): a=None
    if b and not (b[2] if sure else b[0]>=12): b=None
    if a and b and abs(a[0]-b[0])>max(8,.4*max(a[0],b[0])):
        if a[0]>b[0]: b=None
        else: a=None
    if not a and not b: return None
    if a and b: s=min(20,max(-20,(a[1]-b[1])/2/KS)); return (a[0]+b[0])/2,s,-(a[1]+b[1])/2/KC
    if a: return a[0],12,(-a[1]+12*KS)/KC
    return b[0],12,(-b[1]-12*KS)/KC
cache={}
def new(L,k,d):
    R=canon.CUR; g=gun(R)
    if not g: return None
    rho,side,z=g; u=U[d]; gx=rho*u[0]-side*u[1]; gy=rho*u[1]+side*u[0]
    return gx-L[k][1], gy*KS-z*KC-L[k][2]
