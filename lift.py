from time import sleep

def move_lift(elevator_pos, target_floor):
    while elevator_pos != target_floor:
        if target_floor > elevator_pos:
            elevator_pos += 1
        elif target_floor < elevator_pos:
            elevator_pos -= 1

        sleep(1)
        print("Lift at floor:", elevator_pos)

    return elevator_pos



def call_lift():
    while True:
        pickup_floor = int(input("Enter your floor (1 to 10): "))

        if pickup_floor < 1 or pickup_floor > 10:
            print("Kindly enter a valid floor")
        else:
            print(f"You are on floor {pickup_floor}")
            return pickup_floor

def open_door():
    print("Lift arrived")
    sleep(1)
    print("Door opening")
    sleep(1)
    print("Door closing")

def select_floor():
    while True:
        dropoff_floor = int(input("Enter destination floor: "))

        if 1 <= dropoff_floor and dropoff_floor <= 10:
            print(f"Destination floor: {dropoff_floor}")
            return dropoff_floor
        else:
            print("Kindly enter a valid floor (1 to 10)")

def main():
    elevator_pos = 0

    pickup_floor = call_lift()

    elevator_pos = move_lift(elevator_pos, pickup_floor)
    open_door()

    dropoff_floor = select_floor()

    elevator_pos = move_lift(elevator_pos, dropoff_floor)
    open_door()

if __name__ == "__main__":
    main()