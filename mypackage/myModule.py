def top_n (items, n):
    """Returns the top n itemd in array in a descending order  
    Args:
        items (list): list of items to be counted
        n (int): number of top items to return
        
        returns:
        array : top n items in a descending order

        Egs:
            >>> top_n ([8,3,2,7,4], 3)
            [8, 7, 4]

        """
    
    for i in range(n):  # keep sorting until we have the top n items
        for j in range(len(items)-1-i):
            if items[j] > items[j+1]:  # if this item is bigger than next item..
                items[j], items[j+1] = items[j+1], items[j]  # swap the two!

    # get last two items
    top_n = items[-n:]

    # return in descending order
    return top_n[::-1]
