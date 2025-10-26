import yaml
from pathlib import Path
from types import SimpleNamespace
from sharp.models import RegisteredNode

class Config:

    config_path = Path(__file__).parent / 'config.yml'
    config: dict = {}

    @classmethod
    def _to_namespace(cls, obj):
        """Recursively convert dicts to SimpleNamespace."""
        if isinstance(obj, dict):
            return SimpleNamespace(**{k: cls._to_namespace(v) for k, v in obj.items()})
        elif isinstance(obj, list):
            return [cls._to_namespace(i) for i in obj]
        else:
            return obj
        
    @classmethod
    def get_ns(cls) -> SimpleNamespace:
        return cls._to_namespace(cls.config)


    @classmethod
    def load_config(cls) -> dict:
        cls.config = yaml.safe_load((cls.config_path).read_text())
        return cls.get_ns()
    
    @classmethod
    def add_new_params_to_config(cls, registered_node:RegisteredNode):
        new_params = False
        
        if cls.config.get("nodes", None) is None:
            cls.config['nodes'] = {}

        params_for_node = cls.config.get('nodes', {}).get(registered_node.name, {})
        
        if not params_for_node:
            for param_name, default_value in registered_node.params.items():
                if param_name not in params_for_node:
                    new_params = True
                    cls.config['nodes'].setdefault(registered_node.name, {})[param_name] = default_value
        if new_params:
            cls.config_path.write_text(yaml.dump(cls.config))

    @classmethod
    def update_class_params_from_config(cls, registered_node:RegisteredNode) -> RegisteredNode:
        params_for_node = cls.config.get('nodes', {}).get(registered_node.name, {})
        registered_node.cls.set_params(params = params_for_node)
        return registered_node

    @classmethod
    def manage_params(cls, registered_node: RegisteredNode) -> RegisteredNode:
        # add new params to config
        cls.add_new_params_to_config(registered_node)

        # reload config to get updated params
        cls.config = yaml.safe_load((cls.config_path).read_text())

        # update class attributes from config
        return cls.update_class_params_from_config(registered_node)

        
        


        # if they exist, update global class with correct values
        # if they don't exist in the class, add them to the class with default value from config


