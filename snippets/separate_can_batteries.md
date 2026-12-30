!!! warning "Batteries that need their own CAN channel"
    These batteries cannot share a CAN channel with the inverter:

    - **BYD vehicle batteries** (Atto 3, Seal, Dolphin etc.), see the [BYD battery page](/battery/byd_vehicle_atto_3_seal_tang_dolphin_song_and_more.md#software-setup).
    - **BMW i3**, if the inverter uses the **BYD HVS/HVM over CAN** protocol. Both use the same CAN IDs, so they collide.

    Use a board with two CAN channels, such as the [LilyGo T-2CAN](/hardware/lilygo_t_2can.md), or add an [MCP2518 CAN channel](/setup/can_related/can_fd_add_on_mcp2518fd.md).
