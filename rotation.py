"""
Author: Suriyakarthikeyan S
Program: keyf.py
Purpose: The purpose of this program is, for Author atleast, to understand the keyword arguments in functions and python.
"""

"""
We will define a function, that takes input as vector and an angle in radians, by which the function rotates the given vector, and plots it.

"""

# Let's Go step by step. Let's Learn to plot a Vector-----------------------------------

"""
This is just a trail code, means it will help us understand the basic working of the quiver of matplotlib
"""
# let's define a array of vectors

X= np.array([[1,2],[3,7],[1,-1]])

# let's specify the x and y components

x=X[:,0]
y=X[:,1]

# let's plot them

fig=plt.figure(figsize(12,12))
ax=fig.add_subplot(1,1,1)
plt.show()


		

