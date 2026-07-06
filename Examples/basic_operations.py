"""
Purpose: The purpose of this program is to demonstrate the basic operations of the Vector object such as , addition, dot product, magnitude and 
    	 scaling.
    	 
"""
# importing the Vector module ---------------------

from Vector import Vector

# creating a Vector object ------------------------

vector=Vector(1,2)

print(vector)                 # It prints the string repesentation of the Vector object, which indicates successful import


# ----------------- For demonstration let's create two Vector objects -----------------------
v1=Vector(1,1)
v2=Vector(3,-3)


print()

#-------Addition of two vectors using Vadd() -------------------------


v_sum= Vector.Vadd(v1,v2)    # It computes the sum of v1 and v2

print("the sum of the vectors v1 and v2 =",v_sum)


print()
#------ dot product using dot() --------------------------

v_self= Vector.dot(v1,v1)    # dot product of v1 with itself

v_gdot= Vector.dot(v1,v2)    # general dot product of v1 with v2

print("Dot product of v1 with self =",v_self)
print("Dot product of v1 with v2 =",v_gdot)


print()
#------ magnitude using magnitude() --------------------

v1_mag= Vector.magnitude(v1)
v2_mag= Vector.magnitude(v2)

print("Magnitude of v1 = {:.2f}".format(v1_mag))
print("Magnitude of v2 = {:.2f}".format(v2_mag))

print()
#------ Scaling using scale() ---------------------

v1_scaled = Vector.scale(v1,7)
print("the v1 is scaled, now the attributes of v1 is changed to ",v1)





