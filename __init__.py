from picard.plugin3.api import PluginApi


def enable(api: PluginApi):
    """Called when plugin is enabled"""

    # Register hooks
    @api.on_album_metadata_loaded
    def on_album_loaded(album, metadata):
        # Do something with album metadata
        pass

    # Register UI actions
    @api.register_album_action("My Action")
    def my_action(album):
        # Do something when user clicks action
        pass


def disable():
    """Called when plugin is disabled (optional)"""
    # Clean up resources if needed
    pass