#code to rename field so that can be opened in matlab 
import scipy.io
data = scipy.io.loadmat('result.mat')
# rename the problematic field
data['total_time_s'] = data.pop('total_time[s]')
scipy.io.savemat('result_clean.mat', data)

#opening result.npz

import numpy as np

data =  np.load('result.npz')

pressure = data['IR']

print(data['dt_old'])

print(data['dt_new'])

print(data['fs_old'])
print(data['sampling_freq'])

#plotting transfer function for fun cos idk 

import matplotlib.pyplot as plt 

dt = data['dt_new']

pressure = data['IR'].squeeze()

freq = data['freqs']
pos = freq >= 0
TR = data['TR']

time = np.arange(len(pressure))*dt 
print(time)

plt.plot(time, pressure)
plt.title('IR')
plt.show()

plt.plot(freq[pos], 20*np.log10(np.abs(TR[0, pos])))
plt.title('TR')
plt.show()