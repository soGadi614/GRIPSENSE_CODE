def tire_grip(slip):
    if slip <= 0.15:
        return slip / 0.15
    else:
        return max(0.70, 1.0 - 0.30 * ((slip - 0.15) / 0.85))


def run_simulation(use_abs=False):
    bike_speed = 9.0
    wheel_speed = 9.0
    road_grip = 0.35
    time_step = 0.05

    total_time = 0.0
    distance = 0.0

    max_slip = 0.0
    skid_time = 0.0

    mode_name = "GRIPSENSE" if use_abs else "NORMAL BRAKES"
    print(f"\n--- {mode_name} ---")

    while bike_speed > 0.1 and total_time < 6.0:
        slip = (bike_speed - wheel_speed) / max(bike_speed, 0.1)

        brake_power = 1.0

        if use_abs:
            if slip > 0.20:
                brake_power = 0.25
            elif slip > 0.15:
                brake_power = 0.60

        grip_force = road_grip * 9.81 * tire_grip(slip)

        wheel_decel = (brake_power * 14.0) - grip_force

        wheel_speed = max(
            0.0,
            wheel_speed - wheel_decel * time_step
        )

        bike_speed = max(
            0.0,
            bike_speed - grip_force * time_step
        )

        distance += bike_speed * time_step
        total_time += time_step

        current_slip = (
            bike_speed - wheel_speed
        ) / max(bike_speed, 0.1)

        # Ignore slip once bike is almost stopped
        if bike_speed > 1.0:
            max_slip = max(max_slip, current_slip)

            if current_slip > 0.25:
                skid_time += time_step

    print(f"Stopping time: {total_time:.2f} s")
    print(f"Stopping distance: {distance:.1f} m")
    print(f"Maximum slip: {max_slip:.0%}")
    print(f"Time skidding: {skid_time:.2f} s")

    return {
        "time": total_time,
        "distance": distance,
        "max_slip": max_slip,
        "skid_time": skid_time,
    }


normal = run_simulation(False)
gripsense = run_simulation(True)

print("\n--- COMPARISON ---")

print(
    f"Distance improvement: "
    f"{normal['distance'] - gripsense['distance']:.1f} m"
)

print(
    f"Skid-time improvement: "
    f"{normal['skid_time'] - gripsense['skid_time']:.2f} s"
)