"""

The purpose of this program is to Demonstrate the method visualize() from the class Vectors


"""


#-----------importing essential libraries-------------------

import matplotlib.pyplot as plt  #---------------> required for visulaize method

from Vector import Vector


#---------Let's consider a Vector object -------------------------

v1=Vector(5,9)

#-------Visualizing the vector v1 using visualize() -----------------

v1.visualize(0,0)       #---------------> Requires the users to specify the starting point
