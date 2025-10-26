from pathlib import Path
import sys
import importlib
sys.path.append(str(Path.cwd()))
from sharp.utils.setup_logger import setup_logger
from sharp.utils.config import Config
from sharp.models import RegisteredNode


logger = setup_logger()
config = Config.load_config()

class Registry:
    _registry = {}

    @classmethod
    def manage_params(cls):
        new_registry = {}
        for node_name, registered_node in cls._registry.items():
            try:
                new_registry[node_name] = Config.manage_params(registered_node)
            except AttributeError as e:
                logger.warning(f"Error managing params for node '{node_name}': {e} skipping this node.")
                continue
        cls._registry = new_registry

    @classmethod
    def get_params(cls, node_cls):
        params = {}
        for attr in dir(node_cls):
            if not attr.startswith("_") and not callable(getattr(node_cls, attr)):
                params[attr] = getattr(node_cls, attr)
        return params

    @classmethod
    def collect_registered_nodes(cls):
        logger.info("Collecting registered nodes...")
        for node in (Path.cwd() / config.paths.nodes_dir).rglob("*.py"):
            import_path = ".".join(node.relative_to(Path.cwd()).with_suffix("").parts) #'sharp.nodes.dummy'
            class_name = node.stem.capitalize() # 'Dummy'
            node_module = importlib.import_module(import_path)
            node_cls = getattr(node_module, class_name) 
            params = cls.get_params(node_cls)
            cls._registry[class_name] = RegisteredNode(
                name=class_name,
                params=params,
                cls= node_cls
            )

    @classmethod
    def register(cls):
        cls.collect_registered_nodes()
        cls.manage_params()
        return cls._registry

if __name__ == "__main__":
    registered_nodes = Registry.register()