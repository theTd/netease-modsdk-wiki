# -*- coding: utf-8 -*-

import mod.client.extraClientApi as clientApi

class VectorBouncePadClientSystem(object):
    def __init__(self, namespace, systemName):
        print("VectorBouncePadClientSystem init")
        self.ListenForEvent(clientApi.GetEngineNamespace(), clientApi.GetEngineSystemName(), "ClientBlockUseEvent", self, self.OnClientBlockUse)
        self.ListenForEvent(clientApi.GetEngineNamespace(), clientApi.GetEngineSystemName(), "OnLocalPlayerActionClientEvent", self, self.OnLocalPlayerAction)

        self.is_sneaking = False
        self.current_bounce_pad_pos = None

    def OnClientBlockUse(self, args):
        if args["blockName"] == "vb:vector_bounce_pad" and self.is_sneaking:
            print("Player shift-right-clicked the vector bounce pad!")
            self.current_bounce_pad_pos = (args["x"], args["y"], args["z"])

            ui = clientApi.GetUI("vb_config_ui", "vb_config_ui.main")
            if ui:
                ui.ShowUI()
                ui.GetBaseUIControl("/background/horizontal_slider").asSlider().AddValueChangedCallback(self.OnHorizontalSliderChanged)
                ui.GetBaseUIControl("/background/vertical_slider").asSlider().AddValueChangedCallback(self.OnVerticalSliderChanged)
                ui.GetBaseUIControl("/background/direction_slider").asSlider().AddValueChangedCallback(self.OnDirectionSliderChanged)
                ui.GetBaseUIControl("/background/calibrate_button").asButton().AddReleasedCallback(self.OnCalibrateButtonPressed)

    def OnLocalPlayerAction(self, args):
        action_type = args["actionType"]
        if action_type == clientApi.GetMinecraftEnum().PlayerActionType.StartSneak:
            self.is_sneaking = True
        elif action_type == clientApi.GetMinecraftEnum().PlayerActionType.StopSneak:
            self.is_sneaking = False

    def OnHorizontalSliderChanged(self, value):
        playerId = clientApi.GetLocalPlayerId()
        args = {"value": value, "pos": self.current_bounce_pad_pos, "playerId": playerId}
        self.NotifyToServer("vb:horizontal_slider_changed", args)

    def OnVerticalSliderChanged(self, value):
        playerId = clientApi.GetLocalPlayerId()
        args = {"value": value, "pos": self.current_bounce_pad_pos, "playerId": playerId}
        self.NotifyToServer("vb:vertical_slider_changed", args)

    def OnDirectionSliderChanged(self, value):
        playerId = clientApi.GetLocalPlayerId()
        args = {"value": value, "pos": self.current_bounce_pad_pos, "playerId": playerId}
        self.NotifyToServer("vb:direction_slider_changed", args)

    def OnCalibrateButtonPressed(self):
        playerId = clientApi.GetLocalPlayerId()
        rot = clientApi.GetRot()
        args = {"rot": rot, "pos": self.current_bounce_pad_pos, "playerId": playerId}
        self.NotifyToServer("vb:calibrate_direction", args)
