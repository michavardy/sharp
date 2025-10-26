import sys
from pathlib import Path
sys.path.append(str(Path.cwd()))
from sharp.components.registry import Registry
from sharp.components.pipeline import Pipeline

"""
pytest tests/test_integration.py
"""

def test_workflow():
    registered_nodes = Registry.register()
    pipeline = Pipeline(nodes = registered_nodes)
    pipeline.run(input_data="tests/data/girl.jpg")
    assert True


