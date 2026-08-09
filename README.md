# load_npy_into_GMS

## Loading Large 4D-STEM NumPy Data into GMS (Gatan DigitalMicrograph)

4D-STEM datasets can be acquired using various detector systems and acquisition software, resulting in different data formats. For further processing and analysis, these datasets are often converted into NumPy (`.npy`) arrays.

This script provides a simple way to load large 4D-STEM `.npy` datasets directly into **Gatan DigitalMicrograph (GMS)**, a software environment widely used by electron microscopy users.

Once loaded into GMS, the 4D-STEM dataset can be explored using standard GMS tools such as the **SI Picker**, allowing users to interactively navigate the real-space scan and inspect the corresponding diffraction patterns.

For large datasets, transferring the entire NumPy array into a DM image using a single `DM.CreateImage()` operation may result in incomplete data transfer. This script therefore copies the data into the DM image in small chunks, allowing large 4D-STEM datasets to be loaded without reducing the diffraction-pattern size.

---

## Requirements

- Gatan Microscopy Suite (GMS) with Python support
- Python
- NumPy

---

## Input Data Format

The input NumPy array should be a 4D array with the following dimension order:

```text
(Qy, Qx, Ry, Rx)
```

where:

- `Qy`, `Qx` : reciprocal-space dimensions of the diffraction pattern
- `Ry`, `Rx` : real-space scan dimensions

For example:

```text
(512, 512, 100, 100)
```

represents a **100 × 100 real-space scan**, with a **512 × 512 diffraction pattern** recorded at each scan position.

> The reciprocal-space dimensions must come first for use in GMS.

---
<img width="1178" height="691" alt="load_npy_into_GMS" src="https://github.com/user-attachments/assets/5ad1a122-0c9d-4093-b5fc-fc1ae0c92f32" />
