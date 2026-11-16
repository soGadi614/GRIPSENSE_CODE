import time


def run_simulation(use_abs=False):
  # Bike and wheel setup
  bike_speed = 9.0  # Bike speed in meters per second (~20 mph)
  wheel_speed = 9.0  # Wheel spinning speed in m/s
  road_grip = 0.35  # Slippery wet road (dry road is ~0.8)
  time_step = 0.05  # Check sensors every 0.05 seconds
  total_time = 0.0
  distance = 0.0

  mode_name = "SMART ABS / EBS" if use_abs else "NORMAL BRAKE (NO ABS)"
  print(f"\n--- STARTING TEST: {mode_name} ---")

  while bike_speed > 0.1 and total_time < 6.0:
    # 1. Calculate "Slip" (0.0 = perfect grip, 1.0 = total skid)
    slip = (bike_speed - wheel_speed) / max(bike_speed, 0.1)

    # 2. Decide how hard to squeeze the electric brake
    brake_power = 1.0  # Full brake by default
    if use_abs and slip > 0.18:
      # ABS rule: If wheel is slipping more than 18%, ease off the brake!
      brake_power = 0.1

    # 3. Physics: Update wheel spin and bike speed
    # Tire grip tries to keep the wheel spinning with the road
    grip_force = road_grip * 9.81
    if slip > 0.25:
      # Skidding tires lose half their stopping grip!
      grip_force *= 0.5

    # Brake slows down the wheel; road grip slows down the bike
    wheel_decel = (brake_power * 14.0) - grip_force
    wheel_speed = max(0.0, wheel_speed - (wheel_decel * time_step))
    bike_speed = max(0.0, bike_speed - (grip_force * time_step))

    distance += bike_speed * time_step
    total_time += time_step

    # Print status every 0.25 seconds
    if round(total_time * 100) % 25 == 0:
      status = "SKIDDING!" if slip > 0.25 else "Gripping"
      print(
          f"Time: {total_time:.2f}s | Bike: {bike_speed:.1f} m/s | Wheel:"
          f" {wheel_speed:.1f} m/s | {status}"
      )

  print(f"RESULT: Stopped in {total_time:.2f} seconds ({distance:.1f} meters)")


# Run both tests back-to-back to compare!
run_simulation(use_abs=False)
run_simulation(use_abs=True)

