# -*- coding: utf-8 -*-

from mod.common.mod import Mod

@Mod.Binding(name="VectorBouncePadMod", version="0.0.1")
class VectorBouncePadMod(object):

    def __init__(self):
        pass

    @Mod.InitServer()
    def serverInit(self):
        print("VectorBouncePadMod serverInit")
        serverApi.RegisterSystem("VectorBouncePad", "VectorBouncePadServerSystem", "vector_bounce_pad_mod.vector_bounce_pad_bp.VBScripts.vectorBouncePadServerSystem.VectorBouncePadServerSystem")

    @Mod.DestroyServer()
    def serverDestroy(self):
        print("VectorBouncePadMod serverDestroy")

    @Mod.InitClient()
    def clientInit(self):
        print("VectorBouncePadMod clientInit")
        clientApi.RegisterSystem("VectorBouncePad", "VectorBouncePadClientSystem", "vector_bounce_pad_mod.vector_bounce_pad_bp.VBScripts.vectorBouncePadClientSystem.VectorBouncePadClientSystem")

    @Mod.DestroyClient()
    def clientDestroy(self):
        print("VectorBouncePadMod clientDestroy")
