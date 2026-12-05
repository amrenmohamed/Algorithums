arr = [5, 1, 4, 2, 8]   # Tusaale array aan rabno inaan sort-gareyno

for i in range(len(arr)):  
    # Loop-ka dibadda: socodka guud ee array-ga
    for j in range(0, len(arr)-i-1):  
        # Loop-ka gudaha: eega element kasta ilaa element-ka ugu dambeeya ee aan horey u saxnay
        if arr[j] > arr[j+1]:  
            # Haddii element-ka hadda ka weyn yahay kan xiga
            arr[j], arr[j+1] = arr[j+1], arr[j]  
            # Isku beddel labadaba si number-ka weyn u dhaqaaqo midig

print(arr)  
# Daabac array-ga sorted-ka ah
