from ._anvil_designer import Form1Template
from anvil import *

class Form1(Form1Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.

  def geolocator_1_update_location(self, **event_args):
    """This method is called when the user's location is updated"""
    pass

def geolocator_1_update_location(self, lat, lng, **event_args):
    # This method is called when the user's location is updated
    # now = datetime.now(timezone.utc)
    # now = datetime.datetime.now()
    # if self.image_1.visible:
    #   return
    # self.curr_user.text = anvil.server.call('get_curr_user')
    # self.logged_date.text = now.strftime("%Y-%m-%d")
    # self.logged_time.text = now.strftime("%H:%M:%S")
    self.lat.text = lat
    self.lng.text = lng
