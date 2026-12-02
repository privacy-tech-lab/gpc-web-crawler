import sys
import os
sys.path.insert(0, str(os.path.dirname(os.path.abspath(__file__)))+'/fake_node_mods') 
from CmpApi import CmpApi 

def decode(gppString, cmpApi):
    if gppString is None or (isinstance(gppString, float) and gppString != gppString):
        return None
    if isinstance(gppString, str) and gppString.strip().lower() in ("", "null", "none"):
        return None

    try:
        # print(gppString)
        cmpApi.setGppString(gppString)

        obj = cmpApi.getObject()
        if 'tcfeuv2' in obj.keys():
            obj['tcfeuv2']['Created'] = str(obj['tcfeuv2']['Created'])
            obj['tcfeuv2']['LastUpdated'] = str(obj['tcfeuv2']['LastUpdated'])

        if 'tcfcav1' in obj.keys():
            obj['tcfcav1']['Created'] = str(obj['tcfcav1']['Created'])
            obj['tcfcav1']['LastUpdated'] = str(obj['tcfcav1']['LastUpdated'])
        return obj #str(obj)

    except Exception as error:
        print("error-- ", error)
        return "invalid"