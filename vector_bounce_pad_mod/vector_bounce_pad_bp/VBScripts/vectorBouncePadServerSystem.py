# -*- coding: utf-8 -*-

import mod.server.extraServerApi as serverApi
import math

# Constants
FORCE_MULTIPLIER = 10.0

class VectorBouncePadServerSystem(object):
    def __init__(self, namespace, systemName):
        print("VectorBouncePadServerSystem init")
        self.ListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(), "PlayerStepOnBlockEvent", self, self.OnPlayerStepOnBlock)
        self.ListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(), "DamageEvent", self, self.OnDamage)

        self.ListenForEvent("vb", "horizontal_slider_changed", self, self.OnHorizontalSliderChanged)
        self.ListenForEvent("vb", "vertical_slider_changed", self, self.OnVerticalSliderChanged)
        self.ListenForEvent("vb", "direction_slider_changed", self, self.OnDirectionSliderChanged)
        self.ListenForEvent("vb", "calibrate_direction", self, self.OnCalibrateDirection)

        self.protected_players = set()
        self.redstone_comp = serverApi.GetEngineCompFactory().CreateRedStone(serverApi.GetLevelId())
        self.block_entity_comp = serverApi.GetEngineCompFactory().CreateBlockEntityData(serverApi.GetLevelId())

    def OnPlayerStepOnBlock(self, args):
        if args["blockName"] == "vb:vector_bounce_pad":
            pos = (args["x"], args["y"], args["z"])
            dimension_id = args["dimensionId"]

            if self.redstone_comp.GetStrength(pos, dimension_id) > 0:
                print("Player stepped on a powered vector bounce pad!")
                playerId = args["playerId"]

                config = self.block_entity_comp.GetBlockEntityData(dimension_id, pos)
                if not config:
                    config = {"h_force": 1.0, "v_force": 1.0, "rot": (0,0)}

                h_force = config.get("h_force", 1.0)
                v_force = config.get("v_force", 1.0)
                rot = config.get("rot", (0,0))

                # Add player to protected set
                self.protected_players.add(playerId)

                # Apply launch force
                motionComp = serverApi.CreateComponent(playerId, "Minecraft", "motion")
                yaw = math.radians(rot[1])
                vx = -math.sin(yaw) * h_force
                vz = math.cos(yaw) * h_force
                vy = v_force

                motionComp.AddPlayerVelocityMotion((vx, vy, vz), (0,0,0))

    def OnDamage(self, args):
        victimId = args["entityId"]
        if victimId in self.protected_players and args["cause"] == "fall":
            args["damage"] = 0
            self.protected_players.remove(victimId)
            print("Prevented fall damage for player: " + str(victimId))

    def OnHorizontalSliderChanged(self, args):
        pos = tuple(args["pos"])
        playerId = args["playerId"]
        dimension_id = serverApi.GetDimensionId(playerId)
        config = self.block_entity_comp.GetBlockEntityData(dimension_id, pos)
        if not config:
            config = {"h_force": 1.0, "v_force": 1.0, "rot": (0,0)}
        config["h_force"] = args["value"] * FORCE_MULTIPLIER
        self.block_entity_comp.SetBlockEntityData(dimension_id, pos, config)
        print("Updated horizontal force for bounce pad at " + str(pos) + " to " + str(config["h_force"]))

    def OnVerticalSliderChanged(self, args):
        pos = tuple(args["pos"])
        playerId = args["playerId"]
        dimension_id = serverApi.GetDimensionId(playerId)
        config = self.block_entity_comp.GetBlockEntityData(dimension_id, pos)
        if not config:
            config = {"h_force": 1.0, "v_force": 1.0, "rot": (0,0)}
        config["v_force"] = args["value"] * FORCE_MULTIPLIER
        self.block_entity_comp.SetBlockEntityData(dimension_id, pos, config)
        print("Updated vertical force for bounce pad at " + str(pos) + " to " + str(config["v_force"]))

    def OnDirectionSliderChanged(self, args):
        pos = tuple(args["pos"])
        playerId = args["playerId"]
        dimension_id = serverApi.GetDimensionId(playerId)
        config = self.block_entity_comp.GetBlockEntityData(dimension_id, pos)
        if not config:
            config = {"h_force": 1.0, "v_force": 1.0, "rot": (0,0)}

        # We need to preserve the pitch, so we'll just update the yaw
        new_yaw = args["value"] * 360
        old_pitch = config.get("rot", (0,0))[0]
        config["rot"] = (old_pitch, new_yaw)

        self.block_entity_comp.SetBlockEntityData(dimension_id, pos, config)
        print("Updated rotation for bounce pad at " + str(pos) + " to " + str(config["rot"]))

    def OnCalibrateDirection(self, args):
        pos = tuple(args["pos"])
        playerId = args["playerId"]
        dimension_id = serverApi.GetDimensionId(playerId)
        config = self.block_entity_comp.GetBlockEntityData(dimension_id, pos)
        if not config:
            config = {"h_force": 1.0, "v_force": 1.0, "rot": (0,0)}
        config["rot"] = args["rot"]
        self.block_entity_comp.SetBlockEntityData(dimension_id, pos, config)
        print("Updated rotation for bounce pad at " + str(pos) + " to " + str(config["rot"]))
