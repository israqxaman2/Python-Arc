print("Enter two points to define a straightline: ")
x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

if x1 == x2 and y1 == y2: 
    print("These are the same points. Two different points are needed to define a line.")

elif x1 == x2: 
    print("This is a vertical line")
    print("Slope undefined.")
    if x1==0 :
        print("This is the y-axis: every value of y is a y- intercept")
    else:
        print("Y-intercept: None")
        print(f"X-intercept: {x1:g}")
else:
    slope =(y2-y1)/(x2-x1)
    y_intercept = y1 - slope*x1
    print(f"Slope: {slope:.2f}")
    print(f"Y-intercept: {y_intercept:.2f}")
    if slope == 0 and y_intercept == 0:
        print("This is the x-axis: every value of x is a x-intercept")
    elif slope == 0:
        print("This is a horizontal line.")
    else:
        x_intercept = (0 - y_intercept)/slope 
        print(f"X-intercept: {x_intercept:.2f}")