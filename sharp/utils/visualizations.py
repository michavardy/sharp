import matplotlib.pyplot as plt
import numpy as np
import cv2
from typing import Any

def effect_show(image: np.ndarray, cls: type, func_name: str, var_name: str):
    """
    example: effect_show(image, cls, "_denoiseing", "denoising_h")
    """
    img_disp = image.copy()

    if not hasattr(cls, var_name):
        return "this variable does not exist in the class"
    if not hasattr(cls, func_name):
        return "this function does not exist in the class"
    
    results = {"original": img_disp}

    variable_factors = [1, 0.1, 10]

    def apply_effect(cls:type, func_name:str, img: np.ndarray) -> np.ndarray:
        func = getattr(cls, func_name)
        return func(img)
    
    def change_variable(cls:type, var_name: str, value: Any) -> type:
        setattr(cls, var_name, value)
        return cls
    
    for factor in variable_factors:
        cls = change_variable(cls, var_name, getattr(cls, var_name) * factor)
        effected_img = apply_effect(cls, func_name, img_disp)
        results[f"variable x {factor}"] = effected_img
    
    change_variable(cls, var_name, getattr(cls, var_name) * 1)
    
    # ---- Visualization ----
    n = len(results)
    plt.figure(figsize=(4 * n, 4))
    # Main title and subtitle
    plt.suptitle(
        f"Variable Study — Function: {func_name}",
        fontsize=16,
        fontweight='bold',
        y=1.05
    )
    plt.figtext(
        0.5, 0.98,
        f"Variable: {var_name}",
        ha='center',
        fontsize=12,
        style='italic'
    )
    for i, (title, img) in enumerate(results.items()):
        plt.subplot(1, n, i + 1)
        if len(img.shape) == 2:  # grayscale
            plt.imshow(img, cmap='gray')
        else:
            #plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
            plt.imshow(img)
        plt.title(title)
        plt.axis('off')

    plt.tight_layout()
    plt.show()
    


def img_show(image: np.ndarray, title: str = "Image"):
    """Utility function to display an image using matplotlib."""
    plt.imshow(image)
    plt.title(title)
    plt.axis('off')
    plt.show()