#!/usr/bin/python


import sys,gzip


reads={}

fq_in=gzip.open(sys.argv[1],'rb')

while 1:
	l1=fq_in.readline()
	l2=fq_in.readline()
	l3=fq_in.readline()
	l4=fq_in.readline()
	if l1=='':
		break
	if l2 not in reads:
		reads[l2]=[1,l4]
	else:
		reads[l2][0]+=1
fq_out=gzip.open(sys.argv[2],'wb')
n=0
for r in reads:
	n+=1
	fq_out.write('@'+str(n)+'-'+str(reads[r][0])+'\n'+r+'+\n'+reads[r][1])
