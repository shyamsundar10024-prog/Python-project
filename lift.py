from time import sleep

def call_lift():
 while True:
  user_request = int(input("Enter your floor (1 to 10): "))

 if user_request < 1 or user_request > 10:
  print("Kindly enter a valid floor")
 else:
  print(f"You are on floor {user_request}")
 return user_request

def move_lift(current_lift, user_request):
 while current_lift != user_request:
  if user_request > current_lift:
   current_lift += 1
  elif user_request < current_lift:
   current_lift -= 1
   sleep(1)
   print("Lift at floor:", current_lift)
 return current_lift

def open_door():
 print("Lift arrived")
 sleep(1)
 print("Door opening")
 sleep(1)
 print("Door closing")

def select_floor():
 while True:
  destination = int(input("Enter destination floor: "))

 if 1 <= destination <= 10:
  print(f"Destination floor: {destination}")
  return destination
 else:
  print("Kindly enter a valid floor (1 to 10)")

def main():
 current_lift = 0

 user_request = call_lift()

 current_lift = move_lift(current_lift, user_request)
 open_door()

 destination = select_floor()

 current_lift = move_lift(current_lift, destination)
 open_door()

if __name__ == "__main__":
 main()