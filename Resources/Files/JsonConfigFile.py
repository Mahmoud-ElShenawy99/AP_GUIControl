import json


class JsonConfigFile(object):

    def __init__(self):
        self.Configurations = None
        self.load_file()

    def load_file(self):
        try:
            with open("Resources/Files/cfg.json", "r+") as ConfigrationsFile:
                self.Configurations = json.load(ConfigrationsFile)
        except FileNotFoundError:
            print("Coulnd't find the file")
        except json.decoder.JSONDecodeError:
            print("There is a probleme with json file format")
        except:
            print("Error in the file")

    def save_file(self):
        try:
            with open("resources/Files/cfg.json", "w") as testFile:
                json.dump(self.Configurations, testFile, indent=2)
        except:
            print("Couldn't Save File,Configurations may be lost")

    def get_commands(self):
        return self.Configurations.get("Commands", "no such key")

    def get_cameras(self):
        return self.Configurations.get("Cameras", "no such key")

    def get_communication(self):
        return self.Configurations.get("Communication", "no such key")

    def get_thruster(self):
        return self.Configurations.get("Thrusters", "no such key")
    def get_float(self):
        return self.Configurations.get("Float", "no such key")

    def get_boot(self):
        return self.Configurations.get("BootLoader", "no such key")

    def get_PID(self):
        return self.Configurations.get("PID", "no such key")

    def modify_commands(self, key: str, value: str):
        if (key in self.Configurations["Commands"]):
            self.Configurations["Commands"][key] = value
        else:
            print("Key Not Found in Commands")
    def get_raspberryPI(self):
        return self.Configurations.get("RaspberryPI", "no such key")
    def modify_communication(self, key: str, value: str):
        if (key in self.Configurations["Communication"]):
            self.Configurations["Communication"][key] = value
        else:
            print("Key Not Found in Communication")

    def modify_cameras(self, cam_number: str, key: str, value):
        if (cam_number in self.Configurations["Cameras"]):
            if (key in self.Configurations["Cameras"][cam_number]):
                self.Configurations["Cameras"][cam_number][key] = value
            else:
                print("Key not found")
        else:
            print("Camera number not found")


jsonConfigObject = JsonConfigFile()
