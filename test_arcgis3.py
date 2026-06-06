import urllib.request

req = urllib.request.Request("https://gis.conservation.ca.gov/server/rest/services/CGS/FAM_QFaults/FeatureServer/0?f=json", headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req, timeout=10) as response:
        print("Status CA:", response.status)
except Exception as e:
    print("Error CA:", repr(e))
