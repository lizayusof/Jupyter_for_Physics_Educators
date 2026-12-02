import numpy as np
import matplotlib.pyplot as mpl

#data
x = np.array([0,1,2,3])
y = np.array([-1,0.2,0.9,2.1])


#we write the equation as y = Ap 
#where A = [[x 1]] and p=[[m,]]
A = np.vstack([x,np.ones(len(x))]).T

#solve least square method
m,c = np.linalg.lstsq(A,y,rcond=None)[0]

print(m,c)

#create plot
mpl.plot(x,y,'o',label='Original data')
mpl.plot(x, m*x +c , 'r',label='Fitted line')
mpl.xlabel('x')
mpl.ylabel('y')


mpl.legend()
mpl.show()



