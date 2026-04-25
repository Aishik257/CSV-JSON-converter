import json

def csv_to_json():
    data_list = []

    ###CSV input
    with open("data.csv", "r") as f:
        lines = f.readlines()

    headers = lines[0].strip().split(",")

    for line in lines[1:]:
        values = line.strip().split(",")

        row_dict = {}

        for i in range(len(headers)):
            row_dict[headers[i]] = values[i]

        data_list.append(row_dict)

    with open("data.json", "w") as f:
        json.dump(data_list, f, indent=4)

    print("CSV converted to JSON successfully!")

csv_to_json()