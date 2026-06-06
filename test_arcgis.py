import httpx
try:
    print("Testing FEMA...")
    r1 = httpx.get("https://hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer/28",
                   params={"where": "1=0", "outFields": "*", "returnGeometry": "false", "f": "json"},
                   timeout=15.0)
    print("FEMA status:", r1.status_code)
except Exception as e:
    print("FEMA error:", repr(e))

try:
    print("Testing NCES...")
    r2 = httpx.get("https://services1.arcgis.com/Ua5sjt3LWTPigjyD/arcgis/rest/services/Public_School_Locations_Current/FeatureServer/0",
                   params={"where": "1=0", "outFields": "*", "returnGeometry": "false", "f": "json"},
                   timeout=15.0)
    print("NCES status:", r2.status_code)
except Exception as e:
    print("NCES error:", repr(e))
