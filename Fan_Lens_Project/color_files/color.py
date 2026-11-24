from astropy.io import fits
import astropy.units as u
from astropy.coordinates import SkyCoord

# Catalog file names
F356w_catalog_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/fits_files/F356W/jw02078-o002_t003_nircam_clear-f356w_i2d_bsub_gaia_sexcat.fits"
F356w_subcatalog_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/fits_files/F356W/bkg_image_cands_F356W.fits"
F200w_catalog_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/fits_files/F200W/jw02078-o002_t003_nircam_clear-f200w_i2d_bsub_gaia_sexcat.fits"
F115w_catalog_file = "/Users/jvanessen/Fan_Research.git/Fan_Lens_Project/fits_files/F115W/jw02078-o002_t003_nircam_clear-f115w_i2d_bsub_gaia_sexcat.fits"

# Opening catalog files
F356w_catalog = fits.open(F356w_catalog_file)
F356w_subcatalog = fits.open(F356w_subcatalog_file)
F200w_catalog = fits.open(F200w_catalog_file)
F115w_catalog = fits.open(F115w_catalog_file)

# Extracting data from catalog files
F356w_data = F356w_catalog[2].data
F356w_subdata = F356w_subcatalog[1].data
F200w_data = F200w_catalog[2].data
F115w_data = F115w_catalog[2].data

# Retreving RA and DEC from 356W data
F356w_ra = []
F356w_dec = []
for row in F356w_subdata:
    F356w_ra.append(row[8])

for row in F356w_subdata:
    F356w_dec.append(row[9])

# Retreving RA and DEC from F200W data
F200w_ra = []
F200w_dec = []
for row in F200w_data:
    F200w_ra.append(row[8])

for row in F200w_data:
    F200w_dec.append(row[9])

# Retreving RA and DEC from F115W data
F115w_ra = []
F115w_dec = []
for row in F115w_data:
    F115w_ra.append(row[8])

for row in F115w_data:
    F115w_dec.append(row[9])

# Find index numbers for F200W catalog
c_F356w = SkyCoord(ra = F356w_ra * u.degree, dec = F356w_dec * u.degree)
c_F200w = SkyCoord(ra = F200w_ra * u.degree, dec = F200w_dec * u.degree)
idx_F200w, d2d, d3d = c_F356w.match_to_catalog_sky(c_F200w)

act_idx_F200w = []
for idx in idx_F200w:
    act_idx_F200w.append(idx + 1)
print(act_idx_F200w)

F200w_subdata = []
for idx in act_idx_F200w:
    F200w_subdata.append(F200w_data[idx - 1])

# Find index numbers for F115W catalog
c_356w = SkyCoord(ra = F356w_ra * u.degree, dec = F356w_dec * u.degree)
c_F115w = SkyCoord(ra = F115w_ra * u.degree, dec = F115w_dec * u.degree)
idx_F115w, d2d, d3d = c_F356w.match_to_catalog_sky(c_F115w)

act_idx_F115w = []
for idx in idx_F115w:
    act_idx_F115w.append(idx + 1)
print(act_idx_F115w)

F115w_subdata = []
for idx in act_idx_F115w:
    F115w_subdata.append(F115w_data[idx - 1])



c_lens_356w = SkyCoord(ra = F356w_data[1432][8] * u.degree, dec = F356w_data[1432][9] * u.degree)
idx_lens_F200w, d2d, d3d = c_lens_356w.match_to_catalog_sky(c_F200w)
print(idx_lens_F200w + 1)

idx_lens_F115w, d2d, d3d = c_lens_356w.match_to_catalog_sky(c_F115w)
print(idx_lens_F115w + 1)