# Sharp


**Sharp** is an image processing toolkit designed to **clean, simplify, and convert raster images into lightweight vector formats** (SVG), enabling easy use in graphics, web, and design workflows.


---

## Features


- **Noise reduction:** Clean up images from unwanted noise.  
- **Raster to vector conversion:** Convert raster images into SVG format.  
- **Vector simplification:** Reduce complexity while preserving the visual structure.  
- **Lightweight output:** Generate compact, minimal SVG representations of images.  

---

## Planned features

- **DXF export:** For CAD and engineering workflows.  
- **3D output:** Generate 3D models from images for printing or visualization.  


## Installation

to be continued ...

---

## Usage

sharp [Options] -i <img_path> -o <output_path>

| Option           | Description                                      |
| ---------------- | ------------------------------------------------ |
| `-i`, `--input`  | Path to the input image                          |
| `-o`, `--output` | Path to the output SVG                           |
| `--filter`       | Optional filter to apply (e.g., edge, grayscale) |
| | |
| | |
---

## Development

```bash
git clone https://github.com/yourusername/sharp.git
cd sharp
pixi install
pixi run tests
```

## License

This project is licensed under the MIT License.

