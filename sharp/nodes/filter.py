import numpy as np
import cv2
from sharp.components.node import BaseNode
from sharp.utils.setup_logger import setup_logger
from sharp.utils.visualizations import img_show, effect_show
from typing import Literal

logger = setup_logger()

class Filter(BaseNode):
    version = "0.1.0"
    use_denoising: bool = True
    denoising_h: int = 10
    denoising_hColor: int = 10
    denoising_templateWindowSize: int = 7
    denoising_searchWindowSize: int = 21
    use_remove_background: bool = True
    background_removal_algorithm: Literal["simple", "adaptive", "grabcut"] = "simple" 
    simple_threshold: int = 200
    adaptive_blockSize: int = 11
    adaptive_C: int = 2
    grabcut_rect_width_offset: int = 20
    grabcut_rect_height_offset: int = 20
    grabcut_rect_x: int = 10
    grabcut_rect_y: int = 10
    grabcut_iterCount: int = 5

    @classmethod
    def _denoiseing(cls, image: np.ndarray) -> np.ndarray:
        """Denoise the image using Non-Local Means Denoising."""
        
        if not cls.use_denoising:
            return image

        image = cv2.fastNlMeansDenoisingColored(
            src=image, 
            dst=None, 
            h=cls.denoising_h, 
            hColor=cls.denoising_hColor, 
            templateWindowSize=cls.denoising_templateWindowSize, 
            searchWindowSize=cls.denoising_searchWindowSize
        )
        return image
    
    @classmethod
    def _simple_background_removal(cls, image: np.ndarray) -> np.ndarray:
        """Simple background removal using color thresholding."""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        _, mask = cv2.threshold(
            src=gray, 
            thresh = cls.simple_threshold, 
            maxval = 255, 
            type = cv2.THRESH_BINARY_INV
        )
        image = cv2.bitwise_and(image, image, mask=mask)
        return image
    
    @classmethod
    def _adaptive_background_removal(cls, image: np.ndarray) -> np.ndarray:
        """Adaptive background removal using adaptive thresholding."""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        mask = cv2.adaptiveThreshold(
            src=gray, 
            maxValue=255, 
            adaptiveMethod=cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
            thresholdType=cv2.THRESH_BINARY_INV, 
            blockSize=cls.adaptive_blockSize, 
            C=cls.adaptive_C
        )
        image = cv2.bitwise_and(image, image, mask=mask)
        return image
    
    @classmethod
    def _grabcut_background_removal(cls, image: np.ndarray) -> np.ndarray:      
        """Background removal using GrabCut algorithm."""
        mask = np.zeros(image.shape[:2], np.uint8)
        bgdModel = np.zeros((1, 65), np.float64)
        fgdModel = np.zeros((1, 65), np.float64)
        height, width = image.shape[:2]
        rect = (
            cls.grabcut_rect_x, 
            cls.grabcut_rect_y, 
            width - cls.grabcut_rect_width_offset, 
            height - cls.grabcut_rect_height_offset
        )
        cv2.grabCut(
            image, 
            mask, 
            rect, 
            bgdModel, 
            fgdModel, 
            iterCount=cls.grabcut_iterCount, 
            mode=cv2.GC_INIT_WITH_RECT
        )
        mask2 = np.where((mask == 2) | (mask == 0), 0, 1).astype('uint8')
        image = image * mask2[:, :, np.newaxis]
        return image
    
    @classmethod
    def _remove_background(cls, image: np.ndarray) -> np.ndarray:    
        
        if not cls.use_remove_background:
            return image
        
        background_removal_algorithm_map = {
            "simple": cls._simple_background_removal,
            "adaptive": cls._adaptive_background_removal,
            "grabcut": cls._grabcut_background_removal
        }
        
        image = background_removal_algorithm_map[cls.background_removal_algorithm](image)

        return image

    @classmethod
    def _simplify(cls, image: np.ndarray) -> np.ndarray:
        """Simplify the image using bilateral filtering."""
        simplified_image = cv2.bilateralFilter(image, d=9, sigmaColor=75, sigmaSpace=75)
        return simplified_image
    
    @classmethod
    def _sharpen(cls, image: np.ndarray) -> np.ndarray:
        """Sharpen the image using an unsharp mask."""
        gaussian = cv2.GaussianBlur(image, (9, 9), 10.0)
        sharpened = cv2.addWeighted(image, 1.5, gaussian, -0.5, 0)
        return sharpened

    @classmethod
    def _filter_processing(cls, image: np.ndarray) -> np.ndarray:
        """Apply optional image processing steps."""
        # Gaussian Blur (smooths but preserves edges moderately)
        image= cv2.GaussianBlur(image, (5, 5), 0)
        #Median Blur (good for salt-and-pepper noise)
        image = cv2.medianBlur(image, 5)
        #Fast Non-Local Means Denoising (excellent for natural images)
        image = cv2.fastNlMeansDenoisingColored(image, None, h=10, hColor=10, templateWindowSize=7, searchWindowSize=21)
        return image
    
    @classmethod
    def filter_image(cls, image:np.ndarray) -> np.ndarray:
        logger.info(f"[{cls.__name__}] filtering image")
        breakpoint()
        image = cls._denoiseing(image)
        image = cls._remove_background(image)
        image = cls._simplify(image)
        image = cls._sharpen(image)
        image = cls._filter_processing(image)
        return image

    @classmethod
    def run(cls, input_data):
        output = cls.filter_image(input_data)
        return output
