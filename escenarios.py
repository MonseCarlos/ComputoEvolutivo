from scipy.spatial.transform import Rotation as R
from scipy.spatial import cKDTree as T
#from sklearn.neighbors import cKDTree
from datetime import datetime
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d
from random import sample
matplotlib.rcParams['figure.figsize'] = [14, 9]
matplotlib.rcParams['figure.dpi'] = 400

#from google.colab import drive
#import os
#os.listdir()
#drive.mount('/content/drive')
ruta_archivo = 'Set_7.npy'
point_cloud=np.load(ruta_archivo)
#label_path = '/content/drive/MyDrive/Tesis MCRIA/ModelNet40/Train/train_labels.npy'
#label_cloud = np.load(label_path)


#objeto=point_cloud[1,:,:]
ax = plt.axes(projection='3d')#Después creamos unos ejes en 3D para poder colocar los puntos

#Aquí visualizamos los puntos sin color
for i in point_cloud:
  idraw = i
  ax.scatter(idraw[:,0], idraw[:,1], idraw[:,2],'.r', s=0.5, alpha=0.9)

#Aquí ponemos las etiquetas
ax.set_xlabel('X [m]')
ax.set_ylabel('Y [m]')
ax.set_zlabel('Z [m]')

plt.plot(ax)
plt.show()