import urllib.request
import urllib.parse
import json

def test_url(url):
    print("Testing", url)
    params = {"where": "1=0", "outFields": "*", "returnGeometry": "false", "f": "json"}
    query_string = urllib.parse.urlencode(params)
    full_url = url + "?" + query_string
    req = urllib.request.Request(full_url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            print("Status:", response.status)
            body = response.read()
            # print("Response:", body[:200])
            parsed = json.loads(body)
            if "error" in parsed:
                print("ArcGIS Error:", parsed["error"])
            else:
                print("ArcGIS Success!")
    except Exception as e:
        print("Error:", repr(e))

test_url("https://hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer/28")
test_url("https://services1.arcgis.com/Ua5sjt3LWTPigjyD/arcgis/rest/services/Public_School_Locations_Current/FeatureServer/0")
test_url("https://hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer/28/query")
test_url("https://services1.arcgis.com/Ua5sjt3LWTPigjyD/arcgis/rest/services/Public_School_Locations_Current/FeatureServer/0/query")
