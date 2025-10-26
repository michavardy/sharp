import numpy as np
import cv2
from sharp.components.node import BaseNode
from sharp.utils.setup_logger import setup_logger
from sharp.utils.visualizations import img_show

logger = setup_logger()

class Read(BaseNode):
    version = "0.1.0"
    bgr_to_rgb: bool = True
    normalize: bool = False
    uint8_conversion: bool = True
    grey_scale: bool = True


    @classmethod
    def _image_processing(cls, image: np.ndarray) -> np.ndarray:
        """Apply optional image processing steps."""
        if cls.bgr_to_rgb:
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        if cls.grey_scale:
            image = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        
        if cls.normalize:
            image = image.astype(np.float32) / 255.0
        
        if cls.uint8_conversion:
            image = (np.clip(image, 0, 1) * 255).astype(np.uint8) if image.dtype == np.float32 else image.astype(np.uint8)
            
        return image    
    
    @classmethod
    def read_image(cls, path: str) -> np.ndarray:
        logger.info(f"[{cls.__name__}] Reading image from: {path}")
        image = cv2.imread(path) 
        image = cls._image_processing(image)
        return image

    @classmethod
    def run(cls, input_data):
        output = cls.read_image(path=input_data)
        return output
