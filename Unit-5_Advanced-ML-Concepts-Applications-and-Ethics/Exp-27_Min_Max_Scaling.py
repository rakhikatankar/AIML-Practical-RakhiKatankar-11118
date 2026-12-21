data = [10, 20, 30, 40, 50]

minimum = min(data)
maximum = max(data)

scaled = [(x-minimum)/(maximum-minimum) for x in data]

print("Original Data:", data)
print("Scaled Data:", scaled)
