# TCL Infrared for Home Assistant

A Home Assistant custom integration that controls TCL devices through an infrared emitter. It sends the same codes as the original TCL remote. See [Supported devices](#supported-devices) for the devices it supports now.

## Requirements

- Home Assistant 2026.12 or later.
- An infrared emitter in Home Assistant, for example an ESPHome device with an IR LED. Point it at the TCL device.

## Features

For a TCL TV, the integration creates:

- **Media player**: power, volume up and down, mute, play, and stop.
- **Buttons**: one for each remote key. Power, Channel up, Channel down, Up, Down, Left, Right, OK, Back, Exit, Home, Menu, Settings, Info, Input, TV, Live TV, Number pad, Google Assistant, Shortcut, Netflix, Prime Video, YouTube, TCL Channel, Brightness up, Brightness down, Picture settings, Fast forward, Rewind, Red, Green, Yellow, Blue, Subtitle, Text, List, USB, and Number 0 to 9.

## Installation

### Marketplace

1. In Home Assistant, go to **Settings** > **Marketplace**.
2. Add `https://github.com/the-component-factory/tcl_infrared` as a custom repository with the type **Integration**.
3. Install **TCL Infrared**.

### Manual

Copy `custom_components/tcl_infrared` into the `custom_components` folder of your Home Assistant configuration. Then restart Home Assistant.

## Configuration

Go to **Settings** > **Devices & services** > **Add integration** and select **TCL Infrared**. Select the infrared emitter that points at the TCL device.

## Use cases

- Turn on the TV when you start a movie scene.
- Turn the volume down from an automation when the doorbell rings.
- Put TV keys on a dashboard as a remote.

## Examples

### Mute the TV when the doorbell rings

```yaml
automation:
  - alias: "Mute the TV when the doorbell rings"
    triggers:
      - trigger: state
        entity_id: binary_sensor.doorbell
        to: "on"
    actions:
      - action: media_player.volume_mute
        target:
          entity_id: media_player.tcl_tv
        data:
          is_volume_muted: true
```

## Known limitations

- Infrared is one-way. Home Assistant cannot read the state of the device. The media player shows the state that it assumes from the last command.
- The TV has one power code that toggles power. If the TV is on and Home Assistant thinks it is off, **Turn on** turns the TV off.
- The mute code toggles mute. Home Assistant cannot set mute to on or off.
- The codes come from the remote of a TCL Google TV. Other TCL remotes can use other codes for some keys.

## Supported devices

- **TCL TVs** that use the RCA infrared protocol with device code 15. This includes TCL Google TV and Android TV models.
