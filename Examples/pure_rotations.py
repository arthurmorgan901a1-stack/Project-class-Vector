"""
The purpose of this program is to demonstrate the rotate method of the class Vector.

"""


#------  importing the Vector class from the module Vector ------------------------


import numpy as np
from Vector import Vector


#------ To see the Rotation much more clearly, let's create a simple Vector object ------------------

v1= Vector(1,0)
print("the vector v1 before Rotation is {}".format(v1))

print()
#------ Rotation of the vector v1 by pi/2 radians using rotate()------------------

Rotated_v1 = Vector.rotate(v1,(np.pi)/2)

print(r"the vector v1 after Rotation by pi/2 gives {}".format(v1))

print()
#------ Let's rotate it again by pi/2 -------------------

again_Rotate_v1= Vector.rotate(v1,(np.pi)/2)

print(r"Rotating v1 it again by pi/2 gives {}".format(v1))
print()
print("Notice that the object v1 is modifed after this operation.")
