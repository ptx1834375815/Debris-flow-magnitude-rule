#测试新的面积和流量数据获取
import numpy as np
import pandas as pd
data=pd.read_csv(r'E:\data\keke\剖面线新0815泥厚.csv')
base=pd.read_csv(r'E:\data\keke\剖面线新0815下底面.csv')
Q_sum=[]
Ar = []
Ns =[]
Bj=[]
g = 1
mi = 1
t = 1
bbb = 1
r = 1
V=[]
bijiang=1
nishen=1
area =1
hei = 1
for jj in list(base['LINE_ID'].unique()[:-1]):
    bijiang=abs((base.loc[base['LINE_ID'] == jj, 'FIRST_Z'].min() - base.loc[base['LINE_ID'] == jj + 10, 'FIRST_Z'].min())/20)
    float(bijiang)
    Bj.append(bijiang)
    #if jj == 3522:
    #    break
    if jj == 3570:
        break
Bj


for j in list(data['LINE_ID'].unique()[:-1]):
    height = []
    r = data.loc[data['LINE_ID'] == j, 'FIRST_Z'].min()
    for i in data.loc[data['LINE_ID'] == j, :].index:
        hei=(data.loc[i+1, 'FIRST_Z']+data.loc[i, 'FIRST_Z']-2*r)*(data.loc[i+20,'FIRST_DIST']-data.loc[i,'FIRST_DIST'])/40
        height.append(hei)
        area = np.sum(height)
    nishen = data.loc[data['LINE_ID']==j,'FIRST_Z'].max()-r
    float(nishen)
    float(area)
    Ar.append(area)
    Ns.append(nishen)
Ar
Ns
Bj = np.array(Bj)
Ar = np.array(Ar)
Ns = np.array(Ns)

V=11.99472*(pow(Ns,0.666667))*(pow(Bj,0.5))

Q_sum=V * Ar
Q_sum


C=pd.DataFrame({'zu':list(data['LINE_ID'].unique()[:-1]),'Q':Q_sum,'A':Ar,'N':Ns,'B':Bj,'V':V})
C.to_csv('新泥厚等.csv', index=False, sep=',')