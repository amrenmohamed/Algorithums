arr = [4, 2, 1, 0, 3, 2]   # Tusaale array aan rabno inaan sort-gareyno

count = [0] * (max(arr)+1)  
# Samee array count oo leh length = max element + 1  
# Qof kasta ayaa ku jira index u dhigma value-ga array-ga

for n in arr:  
    count[n] += 1  
    # Tirinta: element kasta ee arr, kordhi count-ka index-kiisa  
    # Tusaale: arr-ka = [4,2,1,0,3,2] → count = [1,1,2,1,1,0,...]

out = []  
# Array-ga output-ka ee sorted

for i in range(len(count)):  
    out += [i] * count[i]  
    # Ku dar i ee output-ka sida tirada uu count-ku sheegay  
    # Tusaale: i=2, count[2]=2 → [2,2] ayaa lagu darayaa out

print(out)  
# Daabac array-ga sorted-ka ah
