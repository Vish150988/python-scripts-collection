
import platform

def get_system_info():
    \"""Gets basic system information.\"""
    return {
        'system': platform.system(),
        'node_name': platform.node(),
        'release': platform.release(),
        'version': platform.version(),
        'machine': platform.machine(),
        'processor': platform.processor()
    }

if __name__ == "__main__":
    import json
    print(json.dumps(get_system_info(), indent=4))
