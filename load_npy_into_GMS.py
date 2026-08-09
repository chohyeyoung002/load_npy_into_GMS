import numpy as np
import DigitalMicrograph as DM

# Define file path
# GMS requires the 4D-STEM data shape as (Qy, Qx, Ry, Rx)
file_path = r"C:\path\to\your\4DSTEM_data.npy"

# Load NumPy data
data = np.load(file_path)

print("Input shape:", data.shape)
print("Data type:", data.dtype)

# Create a DM image
img = DM.CreateImage(data)

# Get the NumPy array referencing the DM image memory
dm_data = img.GetNumArray()

print("DM shape:", dm_data.shape)

# Copy the data into the DM image in small chunks
scan_y = data.shape[2]
chunk_size = 5

for y0 in range(0, scan_y, chunk_size):
    y1 = min(y0 + chunk_size, scan_y)

    np.copyto(
        dm_data[:, :, y0:y1, :],
        data[:, :, y0:y1, :]
    )

    print("Copied:", y0, "-", y1)

# Update and display the image
img.SetName("4D-STEM")
img.UpdateImage()
img.ShowImage()