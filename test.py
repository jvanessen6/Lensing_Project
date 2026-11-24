from astropy.io import fits
import matplotlib.pyplot as plt
from os import path

import glafic

fits_image_jw02078 = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/jw02078-o002_t003_nircam_clear-f356w_i2d_bsub_gaia.fits"

hdul = fits.open(fits_image_jw02078)
#hdul.info()
data = hdul[1].data
sub_data = data[2328: 2690, 2224: 2588]
print(data)
print(sub_data)

max = 0
max_c = [0, 0]
for i in range(len(sub_data)):
    for j in range(len(sub_data[i])):
        if sub_data[i][j] > max:
            max = sub_data[i][j]
            max_c = [i, j]

for i in range(len(sub_data)):
    for j in range(len(sub_data[i])):
        if sub_data[i][j] >= ((1/2) * max) - 0.05 and sub_data[i][j] <= ((1/2) * max) + 0.05:
            print("Coords = " + str(i) + ", " + str(j) + ", " + str(sub_data[i][j]))
            break

print("Max intensity = " + str(max) + ", " + str(max_c[0]) + ", " + str(max_c[1]))
#print(data.shape)
print(data.dtype.name)
print(data[100, 200])
print(data[100][200])

hdul.close()
