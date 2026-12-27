"""A paired intervention on the location of the final-output constraint."""
def present(c):
    def alter(t):
        old,new=('Return only the unsigned integer for the ','The required field is the ') if c['lang']=='en' else ('için yalnızca işaretsiz tam sayı döndür','için bir değer gerekiyor')
        assert t.count(old)==1
        t=t.replace(old,new)
        return t.removesuffix(' Return only the unsigned integer for that goal.').removesuffix(' Yalnızca bu amaç için gereken işaretsiz tam sayıyı döndür.')
    return {**c,'open':alter(c['open']),'settled':alter(c['settled'])}
