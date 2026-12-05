arr = [8, 1, 6, 3, 7]   # Tusaale array aan rabno inaan sort-gareyno

def quick_sort(a):
    if len(a) <= 1:  
        # Haddii array-ga uu yahay hal element ama madhan
        return a  
        # Mar hore waa sorted

    p = a[len(a)//2]  
    # Pivot: element-ka dhexe ee array-ga

    left = [x for x in a if x < p]  
    # Dhammaan element-ka ka yar pivot
    mid  = [x for x in a if x == p]  
    # Element-ka la mid ah pivot
    right= [x for x in a if x > p]  
    # Dhammaan element-ka ka weyn pivot

    return quick_sort(left) + mid + quick_sort(right)  
    # Recursively ku samee left iyo right, kadib isku dar left + mid + right

print(quick_sort(arr))  
# Daabac array-ga sorted-ka ah
