import math  
# Write a program to compute the areas of three different 
# shapes: a square, a rectangle, and a circle. Prompt for
# the necessary information, then compute and display the area,
# as follows:

squareSize = int(input("What is the area of a square? ")) # the statement
#inside quote is a string and its wise to  change to integer 
# with int() else there will be issue later

areaofSquare = int(squareSize) * int(squareSize)
print(f"The area of a square is: {areaofSquare}")

lenghtofRectangle = int(input("What is the lenght of the rectangle? "))
widthofRectangle = int(input("What is the width of the rectangle? "))
areaofRectangle = lenghtofRectangle * widthofRectangle
print(f"The area of rectangle is: {areaofRectangle:.1f}")
radiusofcircle = int(input("What is the raduis of a circle? "))
areaofCircle = radiusofcircle ** 2 * math.pi
print(f"The area of circle is: {areaofCircle:.1f} ")



