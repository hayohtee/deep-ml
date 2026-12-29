def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    like = 0
    for i in range(len(taste)):
        like += taste[i] * movie[i]
    return like