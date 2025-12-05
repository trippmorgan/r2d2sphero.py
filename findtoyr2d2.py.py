from spherov2.scanner import find_toys

toys = find_toys(timeout=5.0)
for toy in toys:
    print(f"Found toy: {toy.name}, Address: {toy.address}")
