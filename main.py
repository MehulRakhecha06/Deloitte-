import json
import unittest
import datetime

# Load the data files
try:
    with open("./data-1.json", "r",encoding="utf-8") as f:
        jsonData1 = json.load(f)
    with open("./data-2.json", "r",encoding="utf-8") as f:
        jsonData2 = json.load(f)
    with open("./data-result.json", "r",encoding="utf-8") as f:
        jsonExpectedResult = json.load(f)
except FileNotFoundError as e:
    print(f"Error loading files: {e}")
    print("Please ensure data-1.json, data-2.json, and data-result.json are in the same directory.")

# Convert json data from format 1 to the expected format
def convertFromFormat1(jsonObject):
    locationParts = jsonObject["location"].split("/")
    
    return {
        'deviceID': jsonObject['deviceID'],
        'deviceType': jsonObject['deviceType'],
        'timestamp': jsonObject['timestamp'],
        'location': {
            'country': locationParts[0],
            'city': locationParts[1],
            'area': locationParts[2],
            'factory': locationParts[3],
            'section': locationParts[4]
        },
        'data': {
            'status': jsonObject['operationStatus'],
            'temperature': jsonObject['temp']
        }
    }

# Convert json data from format 2 to the expected format
def convertFromFormat2(jsonObject):
    # Parse ISO 8601 string to a timezone-aware datetime object
    dt = datetime.datetime.strptime(jsonObject['timestamp'], '%Y-%m-%dT%H:%M:%S.%fZ').replace(tzinfo=datetime.timezone.utc)
    # Calculate milliseconds since epoch
    epoch = datetime.datetime(1970, 1, 1, tzinfo=datetime.timezone.utc)
    timestamp = round((dt - epoch).total_seconds() * 1000)

    return {
        'deviceID': jsonObject['device']['id'],
        'deviceType': jsonObject['device']['type'],
        'timestamp': timestamp,
        'location': {
            'country': jsonObject['country'],
            'city': jsonObject['city'],
            'area': jsonObject['area'],
            'factory': jsonObject['factory'],
            'section': jsonObject['section']
        },
        'data': jsonObject['data']
    }

def main(jsonObject):
    if jsonObject.get('device') is None:
        return convertFromFormat1(jsonObject)
    else:
        return convertFromFormat2(jsonObject)


# Test cases using unittest module
class TestSolution(unittest.TestCase):

    def test_sanity(self):
        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(result, jsonExpectedResult)

    def test_dataType1(self):
        result = main(jsonData1)
        self.assertEqual(result, jsonExpectedResult, 'Converting from Type 1 failed')

    def test_dataType2(self):
        result = main(jsonData2)
        self.assertEqual(result, jsonExpectedResult, 'Converting from Type 2 failed')

if __name__ == '__main__':
    unittest.main()