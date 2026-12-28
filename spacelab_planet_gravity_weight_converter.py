PLANETS={"Mercury":3.70,"Venus":8.87,"Earth":9.81,"Moon":1.62,"Mars":3.71,"Jupiter":24.79,"Saturn":10.44,"Titan":1.35,"Pluto":0.62}
def main():
    mass=60; earth_jump=0.45
    print(f"Person mass {mass} kg, Earth jump {earth_jump} m")
    for name,g in PLANETS.items():
        weight=mass*g; jump=earth_jump*9.81/g
        import math; drop=math.sqrt(2*2/g)
        print(f"{name:8s} g={g:5.2f} m/s2 weight={weight:7.1f} N ({weight/9.81:5.1f} kg-eq) jump={jump:4.2f} m 2m-drop={drop:.2f}s")
if __name__=="__main__": main()
