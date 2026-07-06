# Vector: A Python OOP Implementation

## Description

The project implements a class called Vector, and the methods that belong to it in Python. 

## Motivation

1. The original goal was to implement a Python function that rotates a vector, given as a pair of numbers by a specified radians.

2. The function also plots the arrow representation of the vector if a keyword argument `Fig` is `True`

3. Coupling the rotation and visualization made the interface less convenient, as the program pauses execution until the plotting window is closed.
   

4. Representing the vector as an object allowed these operations to be an independent methods, and offer more control over the design.
   

5. This is a learning project that explores the concepts of classes, objects, and methods, and to investigate the flexibility of the classes that meets
   users requirements.



## The class

This Vector class creates an object with two attributes, x_comp (x component), y_comp (y component). 

The object created from the Vector class attempts to represent a 2-dimensional mathematical vector in Cartesian co-ordinate system.

An example is given below that demonstrates the basic structure of the Vector object.

#### Example


```python
my_vector= Vector(1,2)

```
`my_vector` is a Vector object with x component=1 and y_component=2, try `print(my_vector.__dict__)`


## Methods

The methods of the class act on the instance of the class. Methods of this class are defined to resemble the operations of a mathematical vector.
The methods include addition, subtraction, dot product, pure rotation, scaling, magnitude, and there is one additional method called visulalize, which plots the arrow representation of the vector.

Some of the methods change the object itself, some return a new Vector object, and some return a float object. For example, try `help(Vector.scale)`

#### List of methods

- `Vadd()` - Returns a new Vector object that is a sum of two Vector objects.

- `Vsub()` - Returns a new Vector object that is a difference of two Vector objects, the attributes of this new object depend on the order in which the 
             vectors are passed to it.
             

- `dot()` - Returns a float object that is a dot product of the vectors.

- `magnitude()` - Returns the magnitude of the Vector object.

- `scale()` - Scales the Vector object by the specified value (modifies the object itself).

- `rotate()` - Rotates the Vector object by specified value in radians (modifies the object itself).

- `visualize()` - Plots the arrow representation of the Vector object in Cartesian co-ordinate system


## Requirements

- Python 3.x
- numpy

### optional

- matplotlib for `visualize()`

## Examples

Example programs demonstrating the usage of the `Vector` class are available in the `Examples/` directory.




