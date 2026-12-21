# Where stations are located throughout the cource
STATIONS = [2.5, 5, 7, 9, 11, 13, 15, 17, 19, 20.6, 22, 23, 24, 25]

# Fluid replacement percentage
REPLACEMENT_RATE = 0.6

# Max fluid a person can drink at each hydration station
MAX_FLUID_PER_STOP = 200 #mL

def main():
    pace = input("Please enter your pace (min per mile) in the following format xx:xx \n")
    colon_idx = pace.find(":")
    pace = float(pace[:colon_idx] + "." + pace[colon_idx + 1:])
    pace/= 60

    sweat_rate = float(input("Please enter your sweat rate in mL/hr:\n"))

    stops = greedy(pace, sweat_rate)

    if stops != []:
        print(f"you need to stop at mile {stops[0]}", end="")
        if len(stops) > 2: 
            for stop in stops[1:-1]:
                print(f", {stop}", end="")
            print(f", and {stops[-1]}")
        elif len(stops) == 2:
            print(f", and {stops[-1]}")
 

# How much fluid do we need to replace per mile
def fluid_to_replace_per_mile(sweat_rate, pace):
    return (sweat_rate * pace) * REPLACEMENT_RATE

# Max distance a person can go betweeen two stops
def max_distance(pace, sweat_rate):
    return round(MAX_FLUID_PER_STOP / fluid_to_replace_per_mile(sweat_rate, pace))


def greedy(pace, sweat_rate):
    max_dist = max_distance(pace, sweat_rate)

    curr_max_dist = max_dist
    dist_traveled = 0
    stops = []
    for i, dist in enumerate(STATIONS):
        dist_between_stations = dist - dist_traveled

        if dist_between_stations > max_dist:
            # we can't reach the next station no matter what
            print("It's safer to bring a water flask with you :)")
            return []

        if dist_between_stations < curr_max_dist:
            # we can skip this station 
            curr_max_dist -= dist_between_stations
            
        elif dist_between_stations > curr_max_dist:
            # we should've stopped at the previous station
            stops.append(STATIONS[i - 1])

            curr_max_dist = max_dist - dist_between_stations

        else:
            # we need to stop at this station
            stops.append(STATIONS[i])

            curr_max_dist = max_dist  

        dist_traveled = dist


    
    remaining_dist = 26.2 - dist_traveled
    
    if remaining_dist > max_dist:
        # we can't reach the finish line even if we stop
        print("You need a water flask from the last hydration station and the finish line")
        return []

    if remaining_dist > curr_max_dist:
         # we need to stop at the last station
        stops.append(STATIONS[-1])

    return stops


main()

# tests: 
# normal case 10:15 and 500
# high sweat rate: 10:15 and 2000