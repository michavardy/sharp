import numpy as np

class Dummy:
    version = "0.1"
    param1 = "default"
    param2 = 42
    include_transform_1 = True

    def _internal_method(self):
        print("Internal method called")
    
    @classmethod
    def set_params(cls, params: dict):
        """Dynamically inject config parameters into the node instance."""
        for key, value in params.items():
            if hasattr(cls, key):
                setattr(cls, key, value)
            else:
                print(f"[WARN] {cls.__name__}: Unknown param '{key}' ignored.")
    
    @classmethod
    def transform_1(cls):
        print("Transform 1 executed")

    @classmethod
    def run(cls, input_data):

        print(f"[{cls.__name__}] received input: {input_data}")
        
        if cls.include_transform_1:
            cls.transform_1()
        
        output = input_data + " -> Node1"
        return output
