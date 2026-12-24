import json
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Any

class CustomEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Config):
            return obj.__dict__
        if isinstance(obj, Motion):
            return obj.__dict__        
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)

class CustomDecoder(json.JSONDecoder):
    def default(self, obj):
        if isinstance(obj, Motion):
            return obj.__dict__ 
        if isinstance(obj, Config):
            return obj.__dict__
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)

@dataclass
class Motion:
    framerate: int
    loop: bool 
    images: list[list[0, 0, 0, 0]] = None

@dataclass
class Config:
    name: str
    age: int
    motions: dict[str, Motion] = None 

    def __init__(self, name: str, age: int = 0, motions: dict[str, Motion] = None):
        self.name = name
        self.age = age
        self.motions = {}
        if motions:
            for key, value in motions.items():
                if isinstance(value, Motion):
                    self.motions[key] = value
                elif isinstance(value, dict):
                    self.motions[key] = Motion(**value)

    def load(self):
        with open(f"configs/{self.name}.json", encoding="utf-8") as f:
            data = json.load(f, cls=CustomDecoder)
            self.__init__(**data)

    def save(self):
        with open(f"configs/{self.name}.json", "w", encoding="utf-8") as f:
            json.dump(asdict(self), f, cls=CustomEncoder,  ensure_ascii=False, indent=4)

    def dumps(self):
        return json.dumps(self, cls=CustomEncoder,  ensure_ascii=False, indent=4)

#ryu = Config("Ryu")
#ryu.save()
#ryu.load()
#print(type(ryu.motions["idle"]))
#print(ryu.motions['idle'].framerate)

#json_str = ryu.dumps()
#print(json_str)
#print(len(ryu.images["Idle"]))

#ken = Config("Ken", 26, {"Idle": [[0, 0, 0, 0], [1, 1, 1, 1]], "Walk": [[0, 0, 0, 0]]})
#ken.save()
