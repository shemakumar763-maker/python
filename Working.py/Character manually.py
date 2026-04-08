a = input("Enter a string: ")
count = {}
for ch in a:
	if ch in count:  
		count[ch] += 1
	else:
		count[ch] = 1	
print("Character Count:")
for ch in count:
	print(ch, ":", count[ch])