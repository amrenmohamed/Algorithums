arr = [9, 4, 2, 7, 1]   # Tusaale array aan rabno inaan sort-gareyno

for i in range(len(arr)):  
  
    min_i = i  
     
    for j in range(i+1, len(arr)):  
        # Loop-ka gudaha: eeg element kasta oo ka dambeeya i
        if arr[j] < arr[min_i]:  
            # Haddii element-ka hadda ka yar yahay min
            min_i = j  
            # Cusbooneysii index-ka min

    arr[i], arr[min_i] = arr[min_i], arr[i]  
    # Isku beddel element-ka i iyo min_i (element-ka ugu yar ayaa tagaya meesha saxda ah)

print(arr)  
# Daabac array-ga sorted-ka ah
