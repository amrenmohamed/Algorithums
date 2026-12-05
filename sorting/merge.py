arr = [7, 3, 1, 4, 6]   # Tusaale array aan rabno inaan sort-gareyno

def merge_sort(a):
    if len(a) <= 1:  
        # Haddii array-ga uu yahay hal element ama madhan
        return a  
        # Mar hore waa sorted

    mid = len(a)//2  
    # Hel index-ka dhexe
    left = merge_sort(a[:mid])  
    # Recursively sort qaybta bidix
    right = merge_sort(a[mid:])  
    # Recursively sort qaybta midig
    return merge(left, right)  
    # Isku dar labada qaybood ee sorted-ka

def merge(L, R):
    out = []  
    # Array output oo la dhisayo
    i = j = 0  
    # Index-yada bidix (L) iyo midig (R)
    while i < len(L) and j < len(R):  
        # Inta labada array aysan dhammaan
        if L[i] < R[j]:  
            # Haddii element-ka bidix ka yar yahay midig
            out.append(L[i]); i += 1  
            # Ku dar output oo dhaqaaji index-ka bidix
        else:
            out.append(R[j]); j += 1  
            # Haddii midig ka yar → ku dar output oo dhaqaaji index-ka midig
    return out + L[i:] + R[j:]  
    # Ku dar hadhaaga labada array haddii mid ka dhamaado ka hor

print(merge_sort(arr))  
# Daabac array-ga sorted-ka ah
