data = [None] * 10
next_index = [-1] * 10

num_nodes = int(input("How many nodes do you want to enter? "))

head = int(input("Enter the HEAD starting index: "))

for i in range(num_nodes):
    print(f"\n--- Node {i + 1} ---")
    idx = int(input("Enter Index position: "))
    val = int(input("Enter Data value: "))
    nxt = int(input("Enter Next index (-1 for end): "))
    
    data[idx] = val
    next_index[idx] = nxt

print("\n--- Traversal Path ---")
current = head

while current != -1:
    value = data[current]
    print(f"Index {current}: Data = {value}")
    
    current = next_index[current]

print("End of list reached (-1)")