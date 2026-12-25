import matplotlib.pyplot as plt
import numpy as np

xy = [
    [0, 0],
    [0, 2],
    [1, 0],
    [1, 1],
    [2, 0],
    [2, 2]
]
plt.figure()
for [x, y] in xy:
    theta = np.linspace(-np.pi/2, np.pi/2, 50)
    rho = np.cos(theta)*x + np.sin(theta)*y
    plt.plot(theta, rho)

    print(-np.cos(np.pi/4)*x - np.sin(np.pi/4)*y)

plt.xlim((-np.pi/2, np.pi/2))
plt.ylim((2*np.sqrt(2), -2*np.sqrt(2)))
plt.xlabel('Theta')
plt.ylabel('Rho')
plt.show()