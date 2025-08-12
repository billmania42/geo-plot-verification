from shapely.geometry import Point, Polygon, MultiPolygon
import json
import sys
import getopt

def main():

    def usage():
        print('-----------------Error------------------' )
        print('')
        print('geo-python.py --lat=<latitude> --lon=<longitude>')
        print('')
        print('-----------------Error------------------') 
        sys.exit()

    """
    p1 = Point(41.881832, -87.623177) State & Madison, expected to return True
    p2 = Point(41.882071, -87.674125) United Center, expected to return False
    """
    polygon_dict = {}
    try:
       opts, args = getopt.getopt(sys.argv[1:], "h:l:L:") 
    except:
       usage()
    for opt, arg in opts:
       if opt == '-h':
          usage()
       elif opt == '-l':
          lat_coordinate = arg
       elif opt == '-L':
          lon_coordinate = arg

    drop_point = Point(float(lon_coordinate), float(lat_coordinate))

    with open('./chi-loop.geojson') as f:
        geojson_data = json.load(f)


    polygon_dict[(geojson_data.get('properties').get('name'))] = \
            Polygon(geojson_data.get('geometry').get('coordinates')[0])


    for key, values in polygon_dict.items():
        if drop_point.within(values):
            print(f"Drop location {drop_point} in coverage area {key}")
            return True
        else:
            print(f"Drop location {drop_point} NOT in coverage area {key}")
            return False
        

if __name__ == "__main__":

    main()
