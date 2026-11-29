

class camera:
    def __init__(self, photo):
        self.photo = photo

    def take_photo(self):
        print("Photo captured !!")


class phone:
    def __init__(self, call):
        self.call = call

    def make_call(self):
        print("Calling...")


class smartphone(camera, phone):
    def __init__(self, photo, call):
        camera.__init__(self, photo)
        phone.__init__(self, call)

    def browse_internet(self):
        print("Browsing the internet...")


# Instantiate an object (notice the parentheses and arguments)
my_phone = smartphone("portrait.jpg", "123-456-7890")
my_phone.take_photo()
my_phone.make_call()
my_phone.browse_internet()