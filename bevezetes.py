def bekeres():
    print("I/A:")
    input("\tAutó neve: ")
    ev=int(input("\tGyártási dátum: "))
    return ev


def dontes(ev):
    print("I/B:")
    if ev == 2025:
        print("\tfriss gyártás")
    elif ev<2000:
        print("\töreg autó")
    else:
        print("\tátlagos korú")