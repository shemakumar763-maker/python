def count(Name):
    vowles="aeiouAEIOU"
    count=0
    for cha in Name:
        if cha is vowles:
            count += 1
    return count
print(count("Python")) 