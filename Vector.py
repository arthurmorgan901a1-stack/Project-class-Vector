"""
Author:  Suriyakarthikeyan S

Program: Vector.py

Purpose: The objective of this program is to analyze the concept of class, object and methods, and to demonstrate how the object oriented programming 
         provides more flexibility to meet users requirements.
         
"""

#------- Importing the fundemental modules ----------------------------

import numpy as np
import matplotlib.pyplot as plt

#------- Defining the class "Vector" with all the methods a mathematical vector	has -------------------------	
		
class Vector:
	
	"""
	This class represents a 2 dimensional vector.
	
	
	
	Attributes
	------------------
	x_comp: float
		
		the x component of the vector.
		
	y_comp: float
	
		the y component of the vector.
		
	
	
	
	Methods
	------------------		
	
	the class provides methods for common vector operations
	such as rotation, dot product, scaling, addition, subtraction,
	and visualization of the vector object.
	
	Important note
	-------------------
	
	Rotation and scaling modifies the object itself, while addition and subtraction 
	creates new object of the class.
	
	"""
	
	def __init__(self,x_comp,y_comp):
		
		self.x_comp=x_comp
		self.y_comp=y_comp
		
	
	
	def __str__(self):
		
		return "a 2D vector, with x component {:.2f} units, y component {:.2f} units.".format(self.x_comp,self.y_comp)
		
	
	
		
	def rotate(self,angle):
	
		"""
		Roatates the vector by a specifed angle.
		
		Parameters
		-----------------
		angle: float
			
			Rotation angle in radians.
			
		Returns
		----------
		None
			the object itself is modified.
		
		
		"""
		cos=np.cos
		sin=np.sin
		X=np.array([[self.x_comp],[self.y_comp]])
		Rotation_matrix= np.array([[cos(angle),-sin(angle)],[sin(angle),cos(angle)]])
		Rotated_matrix=Rotation_matrix@X
		self.x_comp=Rotated_matrix[0,0]
		self.y_comp=Rotated_matrix[1,0]
		
		
	def scale(self,scale_factor):
		
		'''
		Scales the vector by a specified scaling factor.
		
		Parameters
		-------------
		scale_factor: float
		
			A scalar number that scales the vector.
			
		Returns
		----------
		None
		
			the object itself is modified.
		
		'''
		
		self.x_comp=self.x_comp*scale_factor
		self.y_comp=self.y_comp*scale_factor
		
	
	def magnitude(self):
		
		"""
		Computes the magnitude of the vector
		
		Returns
		----------
		float 
			magnitude of the vector
		
		"""
		x=self.x_comp
		y=self.y_comp
		
		return np.sqrt((x)**2+(y)**2)

	def dot(self,vector):
		
		
		"""
		Computes the dot product
		
		parameters
		------------
		vector: object of the class Vector
		
			a Vector object with the dot product to be computed
		
		
		
		Returns
		----------
		float 
			dot product of the vectors
		
		"""
		
		
		
		return vector.x_comp*self.x_comp+vector.y_comp*self.y_comp


	def Vadd(self,vector):
	
		
		"""
		Computes the addition of two vectors
		
		parameters
		------------
		vector: object of the class Vector
		
			a Vector object with the addition to be computed
		
		
		
		Returns
		----------
		A object of the class Vector.
			
			a new Vector object is returned
		
		"""
		
		
		
		
		x=self.x_comp+vector.x_comp
		y=self.y_comp+vector.y_comp
		
		Object=Vector(x,y)
		return Object
		
	def Vsub(self,vector):
	
		
		"""
		Computes the subtraction of two vectors
		
		parameters
		------------
		vector: object of the class Vector
		
			a Vector object with the subtraction to be computed
		
		
		
		Returns
		----------
		A object of the class Vector.
			
			a new Vector object is returned
		
		"""
		
		
		
		
		
		x=self.x_comp-vector.x_comp
		y=self.y_comp-vector.y_comp
		
		Object=Vector(x,y)
		return Object

	
	def visualize(self,originx,originy):
		
		"""
		Displays the figure that contains the Arrow representation of the vector in cartesian co-ordinates
		
		
		parameters
		------------
		originx: float
			
			x co-ordinate of the tail of the Arrow
		
		originy: float
		
			y co-rodinate of the tail of the Arrow
			
		Returns
		-----------
		Figure object
		
			the plot of the arrow representation of the Vector object in cartesian co-ordianate system
		
		"""
		
		
		
		
		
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









		

