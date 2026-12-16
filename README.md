[![hacs_badge](https://img.shields.io/badge/HACS-Default-orange.svg?style=for-the-badge)](https://github.com/hacs/integration)

# Refoss RPC

This Refoss integration for Home Assistant is developed and maintained by Refoss. Our product and engineering teams provide compatibility and security updates for new Refoss firmware and Home Assistant releases.

Integrate Refoss devices that support the `RPC` protocol into Home Assistant.

**Requirements**: Home Assistant 2025.2.5 or above.

## Installation

### Option A: Via the Home Assistant Marketplace

The built-in Marketplace is available in Home Assistant 2026.11 and later. For earlier versions, use [Manual Installation](#option-b-manual-installation).

1. In Home Assistant, go to **Settings** > **Marketplace**.
2. Search for **Refoss RPC** and open its listing.
3. Select **Install**, review the version in the dialog, and select **Install** again to confirm.
4. Restart Home Assistant if prompted.
5. Proceed to [Configuration](#configuration) to add the integration.

### Option B: Manual Installation

1. Download the latest release from [GitHub Releases](https://github.com/Refoss/refoss_rpc/releases/latest).
2. Copy the `refoss_rpc` folder into the `custom_components` directory of your Home Assistant configuration directory (where `configuration.yaml` is located).

   ```
   ~/.homeassistant/
   ├── configuration.yaml
   ├── secrets.yaml
   └── custom_components/
       └── refoss_rpc/
           ├── __init__.py
           ├── entity.py
           ├── switch.py
           └── ...
   ```

3. Restart Home Assistant.
4. Proceed to [Configuration](#configuration).

## Configuration

1. Navigate to **Settings** → **Devices & Services** → **Add Integration**.
2. Search for **"Refoss RPC"** and select it from the list.
3. Follow the setup wizard.

Or click here: [![Add Integration](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start?domain=refoss_rpc)

## Supported Devices

| Model | Version |
|-------|---------|
| Refoss Smart Wi-Fi Switch, R11 | All |
| Refoss Smart Wi-Fi Plug, P11S | All |
| Refoss Smart Wi-Fi Switch, R21 | All |
| Refoss Smart Energy Monitor, EM06P | All |
| Refoss Smart Energy Monitor, EM16P | All |
| Refoss Smart Energy Monitor, EM01P | All |
