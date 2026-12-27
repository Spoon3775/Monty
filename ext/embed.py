import discord
import datetime 

class EmbedHandler(discord.Embed):
    COLOR = {
        "nor": 0x6ecc9, # Normal response colour 
        "err": 0xff0000, # Error response colour
        "exc": 0xff0000 # Exception response colour 
    }

    def __init__(self, kind = "nor", fields: dict | None = None, **kwargs):
        super().__init__(color = self.COLOR.get(kind, self.COLOR["nor"]), **kwargs)
        for name, value in (fields or {}.items()):
            self.add_field(name = name, value = value)
            
    # Handler implementation for handling additional field additions to the bot 
    def add_fields(self, fields : dict, *, inline : bool = False):
        for name, value in fields.items():
            self.add_field(name = name, value = value, inline = inline)
        return self

