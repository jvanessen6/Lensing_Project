from astropy.io import fits
from astropy.wcs import WCS
import numpy as np

def make_residual(image1_file, image2_file):
    image1 = fits.open(image1_file)
    image1_data = image1["PRIMARY"].data
    #image1.info()
    image2 = fits.open(image2_file)
    #image2.info()
    image2_data = image2["PRIMARY"].data
    #print(image2_data)

    residual_data = image1_data - image2_data
    residual_header = image1["PRIMARY"].header
    primary = fits.PrimaryHDU(residual_data, residual_header)
    #primary.writeto('2nd_gal_residual_10.fits', overwrite = True)
    primary.writeto('2227_3211_3665_3701_dat_residual.fits', overwrite = True)

    image1.close()
    image2.close()

def create_mask(image_file):
    #mask2 = np.ones((10,10), dtype = bool)
    #print(mask2)
    #mask2[4:7, 4:7] = False
    #print(mask2)

    #mask = np.ones((500,500), dtype=bool)
    mask = np.ones((636,636), dtype=bool)
    #mask[320:380, 240:320] = False
    mask[80:110, 485:515] = False
    mask[590:620, 290:320] = False
    mask[210:240, 85:115] = False
    mask[150:200, 85:125] = False
    image = fits.open(image_file)
    #print(image.info())
    image_data = image["PRIMARY"].data
    #print(image_data.dtype)

    masked_image_array = np.ma.masked_array(image_data, mask = mask)
    new_image_data = masked_image_array.filled(fill_value = 0)
    #new_image_data[np.isnan(new_image_data)] = 0.0
    new_image_data = new_image_data.astype(np.float32)
    new_image_header = image["PRIMARY"].header
    primary = fits.PrimaryHDU(new_image_data, new_image_header)
    #primary.writeto('2227_masked_image.fits', overwrite = True)
    primary.writeto('2227_3211_3665_3701_masked_image.fits', overwrite = True)

def mask():
    mask = np.ones((636, 636), dtype=int)
    mask[80:110, 485:515] = 0
    mask[590:620, 290:320] = False
    mask[210:240, 85:115] = False
    mask[150:200, 85:125] = False

    new_image_data = mask.astype(np.int32)
    #new_image_header = image["PRIMARY"].header
    primary = fits.PrimaryHDU(new_image_data)
    #primary.writeto('2227_masked_image.fits', overwrite = True)
    primary.writeto('2227_3211_3665_3701_mask.fits', overwrite = True)


def add(image_file):
    image = fits.open(image_file)
    image_data = image["PRIMARY"].data

    padded_data = np.pad(image_data, pad_width = 50, mode = 'constant', constant_values = 0.0)
    # Add 10 pixels to all sides of the image
    #padded_data = np.pad(image_data, pad_width=10, mode='constant', constant_values=0)

    padded_data = padded_data.astype(np.float32)
    padded_header = image["PRIMARY"].header
    primary = fits.PrimaryHDU(padded_data, padded_header)
    primary.writeto('PSF_2_image.fits', overwrite = True)

if __name__ == "__main__":
    #image1_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/glafic_models/ext_gal_model/ext_gal_model_source.fits"
    #image1_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/fits_files/cutouts/F356W_SCI_500_cutout.fits"
    image1_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/fits_files/masked_images/2227_3211_3665_3701_masked_image.fits"
    #image2_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/glafic_models/ext_gal_model/ext_gal_model_10_image.fits"
    #image2_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/glafic_models/ext_gal_model/ext_gal_model_new_image.fits"
    image2_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/glafic_models/1_lens_model_dat/2227_3211_3665_3701_results/1_lens_model_dat_2227_3211_3665_3701_image.fits"
    make_residual(image1_file, image2_file)
    
    #mask_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/glafic_models/ext_gal_model/2nd_gal_residual_2.fits"
    #mask_file = "/Users/jvanessen/Fan_Research.git/_residual.fits"
    #mask_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/glafic_models/ext_gal_model/2nd_gal_residual.fits"
    mask_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/fits_files/cutouts/F356W_SCI_636_cutout.fits"
    #mask_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/fits_files/cutouts/F356W_SCI_500_cutout.fits"
    #mask_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/fits_files/cutouts/F356W_Lens_1_residuals.fits"
    #mask_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/glafic_models/ext_gal_model/2nd_gal_residual_new.fits"
    #mask_file = "/Users/jvanessen/Fan_Research.git/2nd_gal_residual_9.fits"
    #create_mask(mask_file)

    #psf_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/fits_files/cutouts/Pointings36_F356W_Module_A.fits"
    #add(psf_file)

    #mask()