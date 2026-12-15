class Codec:

    def __init__(self):
        self.urlmap={}
        self.counter=0
        self.base="http://tinyurl.com/"

    def encode(self, longUrl):
        self.counter=self.counter+1
        key=str(self.counter)
        self.urlmap[key]=longUrl
        return self.base+key
        

    def decode(self, shortUrl):
        key=shortUrl.split(self.base)
        return self.urlmap[key[1]]
        

# Your Codec object will be instantiated and called as such:
# codec = Codec()
# codec.decode(codec.encode(url))