# Rotarex DIMES SRG for Home Assistant

Monitor gas cylinders and tanks fitted with a [Rotarex Dimes Wave](https://rotarexsrg.com/category/digital-measurement-system) level sensor in Home Assistant. For each tank, you can see how much gas is left and the battery level of its sensor.

The readings come from the Rotarex cloud: the **ROTAREX DIMES** app on your phone syncs with the sensors over Bluetooth and uploads their measurements. This works wherever the tanks are, for example in a caravan on a camping site while Home Assistant is at home.

If your sensors are within Bluetooth range of Home Assistant, you can also read them directly, without a phone or an account, with [Rotarex DIMES SRG Bluetooth](https://github.com/Rotarex-Innovation/ha-rotarex-ble). You can use both at the same time.

## Installation

Home Assistant 2026.11 or later is required. The integration is available in English, French, German, Spanish, Russian and Slovak, like the ROTAREX DIMES app, and follows the language of your Home Assistant user.

[![Open your Home Assistant instance and open a repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=Rotarex-Innovation&repository=ha-rotarex&category=integration)

1. Select the button above, or go to **Settings** > **Marketplace** and add this repository: `https://github.com/Rotarex-Innovation/ha-rotarex`.
2. Install **Rotarex DIMES SRG**.
3. Restart Home Assistant.

## Prerequisites

1. Install the **ROTAREX DIMES** app on your phone.
2. Create a Rotarex account, then sign in.
3. Add your tanks to the app and check that they sync.
4. Give each tank a name in the app. Home Assistant uses these names for the devices it creates, which makes your tanks easy to tell apart.
5. Have the email address and password of your app account ready.

## Configuration

Go to **Settings** > **Devices & services**, select **Add integration**, and search for **Rotarex DIMES SRG**.

| Field | Description |
| --- | --- |
| Email | The email address you use to sign in to the ROTAREX DIMES app. |
| Password | The password you use to sign in to the ROTAREX DIMES app. |

## Changing your password

If you change your password in the ROTAREX DIMES app, Home Assistant asks you to log in again with a notification, and the sensors are unavailable until you do. To update the credentials yourself, go to **Settings** > **Devices & services** > **Rotarex DIMES SRG**, open the three dots menu and select **Reconfigure**.

## Entities

The integration creates a device for each tank in your Rotarex account, with the following sensors:

| Sensor | Description |
| --- | --- |
| Level | The amount of gas left in the tank, in %. |
| Battery | The battery level of the tank's sensor, in %. Diagnostic entity. |

## Example: get notified when a tank is running low

```yaml
alias: "Notify when the gas tank is running low"
triggers:
  - trigger: numeric_state
    entity_id: sensor.camping_tank_level
    below: 20
actions:
  - action: notify.send_message
    target:
      entity_id: notify.my_device
    data:
      message: "The camping gas tank is below 20%. Time to replace it."
```

## Data updates

The integration polls the Rotarex cloud every 15 minutes. The Rotarex cloud receives new measurements when the ROTAREX DIMES app syncs with your tanks over Bluetooth. If the app has not synced with a tank for a while, Home Assistant keeps showing the last measurements that were uploaded.

## Known limitations

- The integration needs an internet connection. For local access, use [Rotarex DIMES SRG Bluetooth](https://github.com/Rotarex-Innovation/ha-rotarex-ble).
- Tanks that you add to your Rotarex account after setting up the integration appear after you reload the integration.
- A tank whose measurements have not been uploaded by the app yet shows its sensors as unavailable until its first synchronization.

## Troubleshooting

### "Invalid authentication"

The Rotarex cloud does not accept the email address or password you entered.

1. Check your email address and password.
2. Sign in to the ROTAREX DIMES app with the same email address and password to make sure they work.
3. If you changed your password after setting up the integration, Home Assistant shows a notification asking you to log in again: select it and enter your new password. You can also update the email or password at any time from **Settings** > **Devices & services** > **Rotarex DIMES SRG** > the three dots menu > **Reconfigure**.

### "Failed to connect"

Home Assistant cannot reach the Rotarex cloud.

1. Make sure Home Assistant is connected to the internet.
2. Check that the ROTAREX DIMES app can load your tanks.
3. Wait a few minutes and try again.

### A tank from the app does not appear in Home Assistant

Home Assistant only shows the tanks of the Rotarex account used to set up the integration. Tanks added to the account later appear after a reload.

1. Make sure the tank is visible and up to date in the ROTAREX DIMES app.
2. Make sure you use the same Rotarex account in the app and in the integration.
3. Go to **Settings** > **Devices & services**, select **Rotarex DIMES SRG**, and reload the integration.

## Reporting a problem

1. Go to **Settings** > **Devices & services** > **Rotarex DIMES SRG**.
2. Open the three dots menu and select **Download diagnostics**.
3. Open an issue at https://github.com/Rotarex-Innovation/ha-rotarex/issues and attach the file.

The diagnostics file never contains your password or email address.

## Removal

1. Go to **Settings** > **Devices & services**, select **Rotarex DIMES SRG**, and delete it.
2. To remove the files, uninstall **Rotarex DIMES SRG** from **Settings** > **Marketplace**.

## Issues

Report problems at https://github.com/Rotarex-Innovation/ha-rotarex/issues.

## License

MIT, see [LICENSE](LICENSE). This integration is made and supported by Rotarex, not by the Home Assistant project.
