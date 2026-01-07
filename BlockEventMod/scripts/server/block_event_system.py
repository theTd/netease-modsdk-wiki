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
        self.ListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(), "PlayerAttackEntityEvent", self, self.OnPlayerAttackEntity)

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

    def OnPlayerAttackEntity(self, args):
        attackerId = args["playerId"]
        victimId = args["victimId"]

        # Get the EngineType component for both entities
        attackerTypeComp = serverApi.GetEngineCompFactory().CreateEngineType(attackerId)
        victimTypeComp = serverApi.GetEngineCompFactory().CreateEngineType(victimId)

        # Get the entity type strings
        attackerTypeStr = attackerTypeComp.GetEngineTypeStr()
        victimTypeStr = victimTypeComp.GetEngineTypeStr()

        # Get the entity type enums
        attackerType = attackerTypeComp.GetEngineType()
        victimType = victimTypeComp.GetEngineType()
        EntityTypeEnum = serverApi.GetMinecraftEnum().EntityType

        # Prepare the message
        message = "§l§c[Entity Attacked]§r Attacker: {} ({}), Victim: {} ({})".format(attackerId, attackerTypeStr, victimId, victimTypeStr)

        # Check if the victim is a player
        if victimType & EntityTypeEnum.Player == EntityTypeEnum.Player:
            message += " - The victim is a player!"
        elif victimType & EntityTypeEnum.Mob == EntityTypeEnum.Mob:
            message += " - The victim is a mob!"

        # Broadcast the message
        comp = serverApi.GetEngineCompFactory().CreateMsg(serverApi.GetLevelId())
        comp.NotifyToAll(message)


    def UnListenForEvents(self):
        self.UnListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(), "ServerPlayerTryDestroyBlockEvent", self, self.OnPlayerDestroyBlock)
        self.UnListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(), "ItemUseOnBlockServerEvent", self, self.OnPlayerRightClickBlock)
        self.UnListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(), "PlayerAttackEntityEvent", self, self.OnPlayerAttackEntity)

    def Destroy(self):
        self.UnListenForEvents()
