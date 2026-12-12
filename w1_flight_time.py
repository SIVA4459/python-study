
callsign = input("콜사인 : ")
takeoff = input("이륙 시각: ")
landing = input("착륙 시각: ")


t_hh = int(takeoff[:2])
t_mm = int(takeoff[2:])

l_hh = int(landing[:2])
l_mm = int(landing[2:])

takeoff_min = t_hh * 60 + t_mm
landing_min = l_hh * 60 + l_mm

flight_time = (landing_min - takeoff_min) % 1440
flight_time_h = flight_time // 60
flight_time_m = flight_time % 60
flight_time_t = flight_time / 60
print(f"[{callsign}] {takeoff} 이륙 → {landing} 착륙")
print(f"flight_time : {flight_time_h}시간 {flight_time_m}분 ({flight_time}분)")
print(f"로그북 기록 : {flight_time_t:.1f}hr")