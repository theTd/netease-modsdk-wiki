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
        self.ListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(), "AddServerPlayerEvent", self, self.OnPlayerJoin)

    def OnPlayerJoin(self, args):
        playerId = args["id"]
        # Teleport the player to a safe location
        posComp = serverApi.GetEngineCompFactory().CreatePos(playerId)
        posComp.SetFootPos((0, 100, 0))

        # Notify players
        playerComp = serverApi.GetEngineCompFactory().CreatePlayer(playerId)
        playerName = playerComp.GetName()
        msgComp = serverApi.GetEngineCompFactory().CreateMsg(serverApi.GetLevelId())
        msgComp.NotifyToAll("§l§b[Login]§r Player {} has been teleported to (0, 100, 0).".format(playerName))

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
        self.UnListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(), "AddServerPlayerEvent", self, self.OnPlayerJoin)

    def Destroy(self):
        self.UnListenForEvents()
