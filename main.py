from port_scanner import get_open_ports

def main():
    print("=== Prueba 1: scanme.nmap.org con verbose ===")
    result1 = get_open_ports("scanme.nmap.org", [20, 25], True)
    print(result1)
    print("\n---\n")

    print("=== Prueba 2: IP 209.216.230.240 sin verbose ===")
    result2 = get_open_ports("209.216.230.240", [440, 445])
    print(result2)
    print("\n---\n")

    print("=== Prueba 3: Hostname inválido ===")
    result3 = get_open_ports("invalid.hostname", [20, 25])
    print(result3)
    print("\n---\n")

    print("=== Prueba 4: IP inválida ===")
    result4 = get_open_ports("256.256.256.256", [20, 25])
    print(result4)
    print("\n---\n")

if __name__ == "__main__":
    main()
