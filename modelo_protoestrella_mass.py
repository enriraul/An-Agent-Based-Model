import os
import random 
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import math
from scipy import stats
from scipy.spatial import distance
import concurrent.futures
from functools import partial
from datetime import datetime




class Network:

	def __init__(self, Stars, N, Accretable_mass, exp_c, exp_p, m):

		self.Stars = Stars
		self.N = N
		self.Accretable_mass = Accretable_mass
		self.exp_c = exp_c
		self.exp_p = exp_p
		self.m =  m

	def set_stars(self):

		for star_i in range(self.N):
			self.Stars.add_node(star_i, p_m = self.m/float(self.N*self.m) , m = self.m)
		self.Accretable_mass -= self.N


	def add_node(self, mass):

		for mass_i in range(mass):
			stars_set = [star_i for star_i in self.Stars.nodes]
			prob_set = [self.Stars.nodes[k]['p_m'] for k in self.Stars.nodes]
			choice_node =  np.random.choice(stars_set, 1, p = prob_set)[0]	
			self.Stars.nodes[choice_node]['m'] += self.m
			self.update_p()
		self.Accretable_mass -= mass

	def update_p(self):
		sum_mass = sum([ math.pow(self.Stars.nodes[star_i]['m'],self.exp_c) for star_i in self.Stars.nodes])
		for star_i in self.Stars.nodes:
			self.Stars.nodes[star_i]['p_m'] = float(math.pow(self.Stars.nodes[star_i]['m'],self.exp_c ) )/float(sum_mass)

	def ProbFragStar(self, star_i):
		#P_mi = 1.0 - math.pow(self.Stars.nodes[star_i]['m'],-(self.exp_p)) + math.pow(1.0,-(self.exp_p))
		P_mi = math.pow(self.m,-(self.exp_p))  - math.pow(self.Stars.nodes[star_i]['m'],-(self.exp_p)) 
		choice_frag = np.random.choice([0,1], 1, p =[1.0-P_mi, P_mi])[0]
		return choice_frag

	def Frag_Star(self, dist_mode):
		set_nodes = [ x_ni for  x_ni in self.Stars.nodes]

		for star_i in set_nodes:
			if self.ProbFragStar(star_i):
				Dist_mass = self.Stars.nodes[star_i]['m'] - self.m
				Dist_mass = (Dist_mass/self.m)
				self.Stars.nodes[star_i]['m'] = self.m
				if dist_mode:
					for  frag_i in range(round(Dist_mass)):
						self.Stars.add_node(self.N, p_m = 0, m = self.m)
						self.N += 1
				else:
					self.Accretable_mass += Dist_mass
				self.update_p()

class Histogram:

	def __init__(self, Dir):
		self.Dir = Dir
		self.bins = None

	def Bins(self, base, L_m):
		bins = []
		bin = 0
		c = -1.0

		while bin < L_m:
			bin = base**c
			bins.append(bin)
			c += 1.0

		self.bins = bins


	def PlotHistogram(self, Stars, count, cad_data):

		plt.hist(Stars, bins = self.bins, ec="k")
		#, facecolor='none', fill = 'none', histtype= 'step'
		plt.xscale('log')
		plt.yscale('log')
		plt.xlabel('Masa')
		plt.ylabel('No. Protoestrellas')
		plt.xticks([1e-1,1,10,1e2, 1e3,1e4,1e5],fontsize=8)
		plt.yticks([1e-1,1,10,1e2,1e3,1e4,1e5],fontsize=8)
		plt.title(cad_data, fontsize = 10)
		plt.savefig(self.Dir+str(count)+".png",  format="PNG")
		plt.close() 

	def StringData(self, Stars):
		
		Str_x = ""

		for hist_i in Stars:
			Str_x = str(hist_i)+","+ Str_x

		return Str_x


Stars = nx.Graph()
N = 1000
exp_c = 2
exp_p =  10**(-5.0)
base =  math.pow(3,0.5)
Accretable_mass = 1e5

plot_flag = False
frag_ = True
dist_mode = True
m =  0.1

folder_ = "/ec2_ep5_m0_2_"
os.mkdir("."+folder_) 

Nt = Network(Stars, N, Accretable_mass, exp_c, exp_p, m)
Dh = Histogram("."+folder_+folder_)
Dh.Bins(base, Accretable_mass)
Nt.set_stars()

t = 0
f = open("."+folder_+folder_+".txt","w")


while Nt.Accretable_mass > 0:

	Nt.add_node(1)
	if frag_ :
		Nt.Frag_Star(dist_mode)

	t_mass = sum([Nt.Stars.nodes[xm_i]['m'] for xm_i in Nt.Stars.nodes]) 
	cad_data = "M: "+str(t_mass)+", N: "+str(Nt.N)
	Stars_ = [Nt.Stars.nodes[star_mi]['m'] for star_mi in Nt.Stars.nodes]
	if (t%10 == 0) and plot_flag:
		Dh.PlotHistogram(Stars_, t, cad_data)
	hist_x= Dh.StringData(Stars_)
	f.write(str(t)+"\t"+str(hist_x)+"\n")

	t += 1

f.close()