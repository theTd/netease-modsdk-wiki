# -*- coding: utf-8 -*-

import mod.server.extraServerApi as serverApi

@serverApi.Mod
class BlockEventMod(object):
    def __init__(self):
        pass

    @serverApi.Listen("OnInitServer")
    def OnInitServer(self):
        serverApi.RegisterSystem("BlockEventMod", "BlockEventSystem", "BlockEventMod.scripts.server.block_event_system.BlockEventSystem")

    @serverApi.Listen("OnDestroyServer")
    def OnDestroyServer(self):
        pass

    @serverApi.Listen("OnInitClient")
    def OnInitClient(self):
        pass

    @serverApi.Listen("OnDestroyClient")
    def OnDestroyClient(self):
        pass
