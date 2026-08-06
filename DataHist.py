import os
import random 
import numpy as np
import matplotlib.pyplot as plt
import math
from scipy import stats
from scipy.spatial import distance
import concurrent.futures
from functools import partial
from datetime import datetime
import matplotlib.pylab as pylab


class Data:

	def __init__(self, x, bins, x_, y_):
		self.x = x
		self.bins = bins
		self.x_ = x_
		self.y_ = y_
		self.slope = None

	def LoadData(self, f, t_i):
		x_ = []

		for i in f:
			data = i.replace("\n","")
			data = data.split("\t")
			if int(data[0]) == t_i:
				x_ = data[1].split(",")			
		x_.pop()
		self.x = [float(x_i) for x_i in x_]


	def Bins(self, base, L_m):
		bins = []
		bin = 0
		c = 0.0

		while bin < L_m:
			bin = base**c
			bins.append(bin)
			c += 1.0

		self.bins = bins


	def LinearRegression(self, bin_min, bin_max):

		h_y, h_x = np.histogram(self.x, bins = self.bins)	

		aux_x = []
		aux_y = []


		b_x = 0
		for h_i in range(len(h_y)):
			if h_y[h_i] != 0 :
				if bin_min <= b_x and b_x <=bin_max:
					aux_y.append(h_y[h_i])
					aux_x.append(h_x[h_i])
				b_x += 1

		if (len(aux_y) > 2) and  (aux_x[0] == 1.0):
			aux_x.pop(0)
			aux_y.pop(0)
			np.delete(h_y, 0)
			np.delete(h_x, 0)


		slope, intercept, r_value, p_value, std_err = stats.linregress(np.log10(aux_x),np.log10(aux_y))

		y_aux = []
		x_aux = []

		b_x = 0
		b = (10**(intercept))

		for x_i in range(len(h_x)-1):
			if h_y[x_i] != 0:
				if bin_min <= b_x and b_x <=bin_max:
					y_aux.append(b*(h_x[x_i]**slope))
				    #x_aux.append(x_ni[x_i])
					dh_x = (h_x[x_i] + h_x[x_i + 1])/2.0
					x_aux.append(dh_x)
				b_x += 1

		#return x_aux, y_aux, slope
		self.slope = slope
		self.x_ = x_aux
		self.y_ = y_aux



	def PlotHist(self,Dir, cad_data, t_i, cad):
		plt.hist(self.x, bins = self.bins, ec="k")
		print("slopewrite:", slopewrite)
		if slopedraw:

			plt.plot(self.x_, self.y_, color = 'red')
			plt.legend(["Slope: "+str(round(self.slope,2))], prop={"size":14})

		#, facecolor='none', fill = 'none', histtype= 'step'
		if flagplot:
			plt.xscale('log')
			plt.yscale('log')
			plt.xlabel('Mass', fontsize=14)
			plt.ylabel('Stars',fontsize=14)
			plt.xticks([1,10,1e2, 1e3,1e4,1e5],fontsize=14)
			plt.yticks([1,10,1e2,1e3,1e4,1e5],fontsize=14)
			

			#plt.rcParams['axes.labelsize'] = 14
			plt.title(cad_data, fontsize = 10)
			plt.savefig(Dir+str(t_i)+".png",  format="PNG")
			plt.close() 

		if slopewrite:
			if txt:
				with open(cad, "w") as f1:
					h_y, h_x = np.histogram(self.x, bins=self.bins)
					for h_i in range(len(h_y)):
						f1.write(str(h_y[h_i]) + "," + str(h_x[h_i]) + "\n")
			else:
				with open(cad.replace(".txt", ".csv"), "w") as f1:
					h_y, h_x = np.histogram(self.x, bins=self.bins)
					f1.write("bin_left,bin_right,count\n")
					for h_i in range(len(h_y)):
						f1.write(f"{h_x[h_i]},{h_x[h_i+1]},{h_y[h_i]}\n")






Dir = "./ec1_35_ep5_/"
DFile = "ec1_35_ep5_"

f = open(Dir+DFile+".txt", "r")
t_i = 99000
base = math.pow(3,0.5)
Accretable_mass = 1e6
slopedraw = False
slopewrite = True
flagplot = True
txt = False
cad = Dir+DFile+str(t_i)+".txt"
D = Data([],[],[],[])
D.LoadData(f,t_i)
D.Bins(base, Accretable_mass)
D.LinearRegression(2,11)
D.PlotHist(Dir+DFile+"_hist","", t_i, cad)

