"""
Author: Suriyakarthikeyan S
Program: keyf.py
Purpose: The purpose of this program is, for Author atleast, to understand the keyword arguments in functions and python.
"""

"""
We will define a function, that takes input as vector and an angle in radians, by which the function rotates the given vector, and plots it.

"""
import numpy as np
import matplotlib.pyplot as plt
# Let's Go step by step. Let's Learn to plot a Vector-----------------------------------


# This is just a trail code, means it will help us understand the basic working of the quiver of matplotlib

"""
# let's define a array of vectors

X= np.array([[1,2],[3,7],[1,-1]])
origin=np.zeros((3,2))
# let's specify the x and y components

x=X[:,0]
y=X[:,1]

# let's plot them

fig=plt.figure(figsize=(12,12))
ax=fig.add_subplot(1,1,1)
ax.set_xlim(-10,10)
ax.set_ylim(-10,10)
ax.axhline(0,color='gray',linestyle='--')
ax.axvline(0,color='gray',linestyle='--')
ax.quiver(origin[:,0],origin[:,1],x,y,color=['r','b','g'],angles='xy',scale_units='xy',scale=1,width=0.005,alpha=0.6)
ax.scatter(x,y,color=['r','b','g'])
ax.text(X[0,0]+0.1,X[0,1]+0.1,"({},{})".format(X[0,0],X[0,1]))
ax.text(X[1,0]+0.1,X[1,1]+0.1,"({},{})".format(X[1,0],X[1,1]))
ax.text(X[2,0]+0.1,X[2,1]+0.1,"({},{})".format(X[2,0],X[2,1]))
ax.scatter(0,0,color='black',s=50,label="Origin")
ax.set_xlabel("x",fontsize=14)
ax.set_ylabel("y",fontsize=14)

ax.legend()
plt.show()
"""
# Above is a model of the vectors in python, plotted in the cartesian co-ordinate system. It can be used as a reference for future use.

# Let's Get on with our function

# we are going to define a function that will take a vector (pair of numbers) as our input, and apply Linear transformation to it, in the form of anti-clockwise rotation, and gives out a new vector. And the function must hold a clear documentation.

"""
def Rotation(vector,phi,Fig=True):
	
	origin=np.zeros((2,2))
	
	V=np.array([[vector[0]],[vector[1]]])
	
	cos=np.cos
	sin=np.sin
	#----------Let's define a transformation Matrix----------------------------
	
	T=np.array([[cos(phi),-sin(phi)],[sin(phi),cos(phi)]])
	
	k=T@V          # Transfromed V
	T_V=k.T        # Transposing it for computation purpose
	
	#=========== let's Plot all of this=======================================
	
	#-----------initalizing things for plotting------------------------------
	
	U=np.array([[vector[0],vector[1]],[T_V[0,0],T_V[0,1]]])
	x=U[:,0]
	y=U[:,1]
	
	
	if Fig:
		
		fig=plt.figure(figsize=(12,12))
		ax=fig.add_subplot(1,1,1)
		ax.set_xlim(-(vector[0]+5),(vector[0]+5))
		ax.set_ylim(-(vector[1]+5),(vector[1]+5))
		ax.quiver(origin[:,0],origin[:,1],x,y,color=['r','b'],angles='xy',scale_units='xy',scale=1,width=0.005,alpha=0.75)
		ax.scatter(x,y,color=['r','b'])
		ax.text(U[0,0]+0.2,U[0,1],"({:.2f},{:.2f})".format(U[0,0],U[0,1]))
		ax.text(U[1,0]+0.2,U[1,1],"({:.2f},{:.2f})".format(U[1,0],U[1,1]))
		ax.axhline(0,color='gray',linestyle='--')
		ax.axvline(0,color='gray',linestyle='--')
		ax.scatter(0,0,color='black',s=50,label='Origin')
		ax.set_xlabel(r'$x$',fontsize=20)
		ax.set_ylabel(r'$y$',fontsize=20)
		ax.set_title("Unitary Transformation of the vector {} by the Radians of {:.2f}".format((vector[0],vector[1]),phi))
		ax.legend()
		
		
		
		
		
		
	
	else:
	
		print("To visualize the Transformation, use the Keyword argument Fig=True")
	
	
	if Fig:
	
		plt.show()
		plt.close()
	return T_V
		
"""	

# Actually, a change plans. We are going to define a class, named vectors that will have the properties of the vectors and methods to it. Just an idea, let's see how it works out.

class Vector:
	
	# we are defining this class, but as usual a vector, expressed as a pair of numbers. So we give those attributes at the point of initializing
	
	
	
	def __init__(self,x_comp,y_comp):
		
		self.x_comp=x_comp
		self.y_comp=y_comp
		
	
	def __str__(self):
		
		return "a 2D vector, with x component {:.2f} units, y component {:.2f} units.".format(self.x_comp,self.y_comp)
		
	
	
		
	def rotation(self,angle):
	
		# Defining a Transformation matrix here
		
		cos=np.cos
		sin=np.sin
		X=np.array([[self.x_comp],[self.y_comp]])
		Rotation_matrix= np.array([[cos(angle),-sin(angle)],[sin(angle),cos(angle)]])
		Rotated_matrix=Rotation_matrix@X
		self.x_comp=Rotated_matrix[0,0]
		self.y_comp=Rotated_matrix[1,0]
		
		
	def scaling(self,scale_factor):
		
		self.x_comp=self.x_comp*scale_factor
		self.y_comp=self.y_comp*scale_factor
		
	
	def visualize(self,originx,originy):
		
		xcomp=self.x_comp
		ycomp=self.y_comp
		
		fig=plt.figure(figsize=(12,12))
		ax=fig.add_subplot(1,1,1)
		ax.quiver(originx,originy,self.x_comp,self.y_comp,color='b',angles='xy',scale_units='xy',scale=1,width=0.005,alpha=0.75)
		ax.scatter(originx+self.x_comp,originy+self.y_comp,color="b")
		ax.text(originx+self.x_comp+0.1,originy+self.y_comp+0.1,"({:.2f},{:.2f})".format(self.x_comp,self.y_comp))
		ax.set_title("Plot of Vector with x component {:.2f}, y component {:.2f}, represented as ({:.2f},{:.2f})".format(xcomp,ycomp,xcomp,ycomp))
		ax.scatter(originx,originy,color="black",label="Origin")
		ax.set_xlim(-10,10)
		ax.set_ylim(-10,10)
		ax.axhline(originx,color='gray',linestyle='--')
		ax.axvline(originy,color='gray',linestyle='--')
		ax.set_xlabel(r'$x$',fontsize=20)
		ax.set_ylabel(r'$y$',fontsize=20)
		ax.legend()
		plt.show()
		plt.close()
			
			
	def magnitude(self):
		
		x=self.x_comp
		y=self.y_comp
		
		return np.sqrt((x)**2+(y)**2)

	def dot(self,vector):
	
		return vector.x_comp*self.x_comp+vector.y_comp*self.y_comp

if __name__ == "__main__":


	vector=Vector(1,1)
	
	print(vector)
	print(type(vector))
	#vector.Visualize()
	#vector.Translation(2,2)
	#vector.Visualize()

	vector.rotation((np.pi)/2)
	vector.visualize(0,0)
	print(type(vector.magnitude()))
	














		

