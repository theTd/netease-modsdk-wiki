# -*- coding: utf-8 -*-

import mod.client.extraClientApi as clientApi
import math

ClientSystem = clientApi.GetClientSystemCls()

class TrajectoryClientSystem(ClientSystem):
    def __init__(self, namespace, systemName):
        super(TrajectoryClientSystem, self).__init__(namespace, systemName)
        self.ListenForEvents()

    def ListenForEvents(self):
        self.ListenForEvent(clientApi.GetEngineNamespace(), clientApi.GetEngineSystemName(), "ClientChatEvent", self, self.OnClientChat)

    def OnClientChat(self, args):
        message = args["message"]
        parts = message.split(" ")
        command = parts[0]

        if command == "/drawarc":
            self.DrawTrajectory()
            # Cancel the chat event so the message doesn't appear in the chat
            args["cancel"] = True


    def DrawTrajectory(self):
        localPlayerId = clientApi.GetLocalPlayerId()

        # Get player position and rotation
        posComp = clientApi.GetEngineCompFactory().CreatePos(localPlayerId)
        rotComp = clientApi.GetEngineCompFactory().CreateRot(localPlayerId)
        playerPos = posComp.GetPos()
        playerRot = rotComp.GetRot()

        # Constants
        gravity = -9.8  # Acceleration due to gravity (m/s^2)
        initialVelocity = 20.0  # Muzzle velocity (m/s)
        timeStep = 0.1  # Time between each point in the arc
        numSteps = 30  # Number of points to draw

        # Calculate the direction vector from player's rotation
        pitch = math.radians(-playerRot[0])
        yaw = math.radians(playerRot[1] + 90) # Adjust yaw to match Minecraft's coordinate system

        dir_x = math.cos(pitch) * math.cos(yaw)
        dir_y = math.sin(pitch)
        dir_z = math.cos(pitch) * math.sin(yaw)

        # Draw the arc
        for i in range(numSteps):
            t = i * timeStep

            # Calculate the position of the point in the arc at time t
            dx = initialVelocity * dir_x * t
            dy = initialVelocity * dir_y * t + 0.5 * gravity * t * t
            dz = initialVelocity * dir_z * t

            particlePos = (playerPos[0] + dx, playerPos[1] + dy, playerPos[2] + dz)

            # Create a particle at the calculated position
            # NOTE: We are assuming a simple particle exists at this path.
            # If not, this will need to be created in the resource pack.
            particleId = self.CreateEngineParticle("effects/particles/dot.json", particlePos)
            if particleId:
                particleControlComp = clientApi.GetEngineCompFactory().CreateParticleControl(particleId)
                particleControlComp.Play()

                # Schedule the particle to be destroyed after a short time
                gameComp = clientApi.GetEngineCompFactory().CreateGame(clientApi.GetLevelId())
                gameComp.AddTimer(0.5, self.DestroyEntity, particleId)


    def UnListenForEvents(self):
        self.UnListenForEvent(clientApi.GetEngineNamespace(), clientApi.GetEngineSystemName(), "ClientChatEvent", self, self.OnClientChat)

    def Destroy(self):
        self.UnListenForEvents()
