import json


class Utils:

    def read_json(self, file_path):
        with open(file_path, 'r') as file:
            data = json.load(file)
        return data


if __name__ == "__main__":
    obj = Utils()
    data = obj.read_json("sample_data.json")
    print(data)