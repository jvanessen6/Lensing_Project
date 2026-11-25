import numpy as np
from astropy.io import fits
from astropy.nddata import Cutout2D
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
import astropy.units as u
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from matplotlib.patches import Circle
from matplotlib_scalebar.scalebar import ScaleBar
import json

plt.rcParams['axes.labelsize'] = 28
plt.rcParams['xtick.labelsize'] = 28
plt.rcParams['ytick.labelsize'] = 28
plt.rcParams['axes.titlesize'] = 28


def JWST_photo_plot():
    fits_file = "../fits_files/jw02078-o002_t003_nircam_clear-f356w_i2d_bsub_gaia.fits"
    hdu = fits.open(fits_file)
    image_data = hdu["SCI"].data
    wcs = WCS(hdu['SCI'].header)

    position = (2760, 2495)
    size = (750, 1360)
    cutout = Cutout2D(image_data, position=position, size=size, wcs=wcs)

    quasar_base_color = (1.0, 0.0, 1.0)
    face_quasar = quasar_base_color + (0.0,)
    edge_quasar = quasar_base_color + (1.,)

    lens_base_color = (0.0, 1.0, 0.0)
    face_lens = lens_base_color + (0.0,)
    edge_lens = lens_base_color + (1.,)

    back_base_color = (1.0, 0.0, .0)
    face_back = back_base_color + (0.0,)
    edge_back = back_base_color + (1.,)

    fig, ax = plt.subplots(figsize=(14,8))
    ax.imshow(cutout.data, cmap="grey", origin="lower", vmin=0.000001, vmax=0.2)
    x_ticks = np.linspace(0, 1360, 10)
    y_ticks = np.linspace(0, 750, 8)
    quasar = Circle((1257, 243), radius=50, facecolor=face_quasar, edgecolor=edge_quasar)
    lens1 = Circle((316.15, 390.25), radius=70, facecolor=face_lens, edgecolor=edge_lens)
    background1 = Circle((495.21, 171.3), radius=20, facecolor=face_back, edgecolor=edge_back)
    background2 = Circle((306.78, 681.95), radius=20, facecolor=face_back, edgecolor=edge_back)
    background3 = Circle((98.98, 301.72), radius=20, facecolor=face_back, edgecolor=edge_back)
    background4 = Circle((100.63, 264.18), radius=20, facecolor=face_back, edgecolor=edge_back)
    ax.add_patch(quasar)
    ax.text(1257, 163, "J0218+0007", color="white", fontsize=15, horizontalalignment="center", verticalalignment="center")
    ax.add_patch(lens1)
    ax.text(316.15, 290.25, "Foreground Galaxy", color="white", fontsize=15, horizontalalignment="center", verticalalignment="center")
    ax.add_patch(background1)
    ax.text(470.21, 171.3, "1", color="white", fontsize=15, horizontalalignment="right", verticalalignment="center")
    ax.add_patch(background2)
    ax.text(281.78, 681.95, "2", color="white", fontsize=15, horizontalalignment="right", verticalalignment="center")
    ax.add_patch(background3)
    ax.text(73.98, 301.72, "3", color="white", fontsize=15, horizontalalignment="right", verticalalignment="center")
    ax.add_patch(background4)
    ax.text(75.63, 264.18, "4", color="white", fontsize=15, horizontalalignment="right", verticalalignment="center")
    ax.set_xticks(x_ticks)
    ax.set_xticklabels([])
    ax.set_yticks(y_ticks)
    ax.set_yticklabels([])

    x0, y0 = 1360 * 0.9, 750 * 0.9
    origin_sky = wcs.pixel_to_world(x0, y0)
    arrow_length = 5*u.arcsec
    north_sky = origin_sky.directional_offset_by(position_angle=0*u.deg, separation=arrow_length)
    east_sky = origin_sky.directional_offset_by(position_angle=90*u.deg, separation=arrow_length)
    x_north, y_north = wcs.world_to_pixel(north_sky)
    x_east, y_east = wcs.world_to_pixel(east_sky)
    arrow_props = dict(arrowstyle="-|>, head_length=0.6, head_width=0.3", color="green", lw=1.5)
    ax.annotate("", xy=(x_north, y_north), xytext=(x0, y0), xycoords="data", textcoords="data",
                arrowprops=arrow_props, color="green", ha="left", va="center", fontweight="bold")
    ax.annotate("", xy=(x_east, y_east), xytext=(x0, y0), xycoords="data", textcoords="data",
                arrowprops=arrow_props, color="green", ha="right", va="bottom", fontweight="bold")
    pad=1.12
    ax.text(x0 + pad * (x_north - x0), y0 + pad * (y_north - y0), "N",
        color="green", ha="center", va="center", fontweight="bold")
    ax.text(x0 + pad * (x_east - x0), y0 + pad * (y_east - y0), "E",
        color="green", ha="center", va="center", fontweight="bold")

    scalebar = ScaleBar(dx=0.03149964, units="''", dimension="angle", location="lower right")
    ax.add_artist(scalebar)
    fig.savefig("JWST_labeled_photo.png", dpi=500)
    # plt.show()

def spectral_plot():
    spectral_file = open("./specdash-data.json")
    spectral_data = json.load(spectral_file)
    wavelength_data = spectral_data["traces"]["2969090214007433216"]["wavelength"]
    flux_data = spectral_data["traces"]["2969090214007433216"]["flux"]

    fig, ax = plt.subplots(figsize=(14, 8))
    ax.plot(wavelength_data, flux_data, "g")
    ax.set_xlabel("Wavelength (Angstroms)")
    ax.set_ylabel(r"Flux ($10^{-16} {\rm ~erg~s}^{-1}{\rm ~cm}^{-2}{\rm ~Å}^{-1}$)")
    ax.set_title("J021846.17+000741.9 Spectrum, z=0.273")
    ax.set_xlim(xmin=min(wavelength_data), xmax=(max(wavelength_data)))
    ax.minorticks_on()
    ax.yaxis.get_offset_text().set_visible(False)
    

    ax.text(6370, 1.1e-16, "OIII", fontsize=12, horizontalalignment="center", verticalalignment="bottom")
    ax.vlines(x=6315.9436, ymin=0.85e-16, ymax=1.1e-16, color="black", linewidth=2)
    ax.vlines(x=6376.9920, ymin=0.85e-16, ymax=1.1e-16, color="black", linewidth=2)

    ax.text(6591.4921, 0.2e-16, "MG", fontsize=12, horizontalalignment="center", verticalalignment="top")
    ax.vlines(x=6591.4921, ymin=0.45e-16, ymax=0.2e-16, color="black", linewidth=2)

    ax.text(5010.1516, 0.7e-16, "K", fontsize=12, horizontalalignment="center", verticalalignment="bottom")
    ax.vlines(x=5010.1516, ymin=0.45e-16, ymax=0.7e-16, color="black", linewidth=2)

    ax.text(5054.4764, -0.3e-16, "H", fontsize=12, horizontalalignment="center", verticalalignment="top")
    ax.vlines(x=5054.4764, ymin=-0.05e-16, ymax=-0.3e-16, color="black", linewidth=2)

    ax.text(4747.2444, 0.7e-16, "OII", fontsize=12, horizontalalignment="center", verticalalignment="bottom")
    ax.vlines(x=4747.2444, ymin=0.45e-16, ymax=0.7e-16, color="black", linewidth=2)

    ax.text(5138.5422, 0.9e-16, "G", fontsize=12, horizontalalignment="center", verticalalignment="bottom")
    ax.vlines(x=5138.5422, ymin=0.65e-16, ymax=0.9e-16, color="black", linewidth=2)

    ax.text(8554.3987, 1.15e-16, "SII", fontsize=12, horizontalalignment="center", verticalalignment="bottom")
    ax.vlines(x=8554.3987, ymin=.875e-16, ymax=1.125e-16, color="black", linewidth=2)

    ax.text(7506.8675, 1.15e-16, "Na D", fontsize=12, horizontalalignment="center", verticalalignment="bottom")
    ax.vlines(x=7506.8675, ymin=0.9e-16, ymax=1.15e-16, color="black", linewidth=2)

    ax.text(6191.6504, 1.05e-16, r"$H\beta$", fontsize=12, horizontalalignment="center", verticalalignment="bottom")
    ax.vlines(6191.6504, ymin=0.8e-16, ymax=1.05e-16, color="black", linewidth=2)

    ax.text(8339.9367, 0.05e-16, "NII", fontsize=12, horizontalalignment="center", verticalalignment="top")
    ax.vlines(8339.9367, ymin=0.3e-16, ymax=0.05e-16, color="black", linewidth=2)

    
    fig.savefig("spectral_plot.png", dpi=500)
    #plt.show()


def main():
    JWST_photo_plot()
    spectral_plot()


if __name__ == "__main__":
    main()