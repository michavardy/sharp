import sys
from pathlib import Path
sys.path.append(str(Path.cwd()))
from typing import Any
from sharp.models import RegisteredNode
from sharp.utils.setup_logger import setup_logger
from sharp.utils.config import Config

logger = setup_logger()
config = Config.load_config()

class Pipeline:
    """Sequentially run nodes"""

    def __init__(self, nodes:dict[str,RegisteredNode]):
        self.nodes = nodes
        self.sequence = []
        self.version = config.pipeline.version
        self.init_sequence()

    def init_sequence(self):
        self.sequence = [self.nodes[name] for name in config.pipeline.sequence]

    def run(self, input_data:Any):

        output = input_data

        for node in self.sequence:
            output = node.cls.run(input_data = output)

        return output
