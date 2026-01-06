# -*- coding: utf-8 -*-

import mod.server.extraServerApi as serverApi

ServerSystem = serverApi.GetServerSystemCls()

class BlockEventSystem(ServerSystem):
    def __init__(self, namespace, systemName):
        super(BlockEventSystem, self).__init__(namespace, systemName)
        self.ListenForEvents()

    def ListenForEvents(self):
        self.ListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(), "ServerPlayerTryDestroyBlockEvent", self, self.OnPlayerDestroyBlock)
        self.ListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(), "ItemUseOnBlockServerEvent", self, self.OnPlayerRightClickBlock)

    def OnPlayerDestroyBlock(self, args):
        playerId = args["playerId"]
        playerComp = serverApi.GetEngineCompFactory().CreatePlayer(playerId)
        playerName = playerComp.GetName()
        blockPos = (args["x"], args["y"], args["z"])

        comp = serverApi.GetEngineCompFactory().CreateMsg(serverApi.GetLevelId())
        comp.NotifyToAll("§l§e[Block Event]§r Player {} left-clicked a block at {}".format(playerName, blockPos))

    def OnPlayerRightClickBlock(self, args):
        playerId = args["entityId"]
        playerComp = serverApi.GetEngineCompFactory().CreatePlayer(playerId)
        playerName = playerComp.GetName()
        blockPos = (args["x"], args["y"], args["z"])

        comp = serverApi.GetEngineCompFactory().CreateMsg(serverApi.GetLevelId())
        comp.NotifyToAll("§l§a[Block Event]§r Player {} right-clicked a block at {}".format(playerName, blockPos))

    def UnListenForEvents(self):
        self.UnListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(), "ServerPlayerTryDestroyBlockEvent", self, self.OnPlayerDestroyBlock)
        self.UnListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(), "ItemUseOnBlockServerEvent", self, self.OnPlayerRightClickBlock)

    def Destroy(self):
        self.UnListenForEvents()
