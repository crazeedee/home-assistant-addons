# Home Assistant Add-ons

Customised fork of [BenWolstencroft/home-assistant-addons](https://github.com/BenWolstencroft/home-assistant-addons), focused on the Argon ONE v5 OLED display add-on.

## Available Add-ons

### [Argon ONE OLED Display](argon-oled-addon/)

Display system information on your Argon ONE case's OLED screen.

**Features:**
- 🖥️ Display system information on 128x64 OLED screen
- 📊 Multiple screens: Logo, Clock, CPU, RAM, Storage, Temperature, IP, QR Code, HA Status
- 🔄 Automatic screen rotation with configurable duration
- 🌡️ Temperature display in Celsius or Fahrenheit
- ⚡ Real-time system monitoring
- 📱 QR code for quick Home Assistant access
- 🏠 Home Assistant system status monitoring
- 🔘 Physical button support to manually cycle screens

[View Documentation →](argon-oled-addon/README.md)

## Installation

### Method 1: Add Repository to Home Assistant

1. Go to **Settings** → **Add-ons** → **Add-on Store**
2. Click the **⋮** menu (three dots) in the top right
3. Select **Repositories**
4. Add: `https://github.com/crazeedee/home-assistant-addons`
5. Click **Add**
6. Install the desired add-on from the store

### Method 2: Manual Installation

1. Copy the addon folder to your Home Assistant `addons` directory
2. Restart Home Assistant
3. Install from the local add-ons section

## Requirements

Requirements vary by add-on. See individual add-on documentation for specific requirements.

## Support

- 🐛 [Report Issues](https://github.com/crazeedee/home-assistant-addons/issues)
- 💬 [Home Assistant Community](https://community.home-assistant.io/)
- 📖 Documentation - See individual add-on folders

## Repository Structure

```
home-assistant-addons/
├── argon-oled-addon/          # Argon ONE OLED Display Add-on
│   ├── argon_oled.py          # Main Python script
│   ├── run.sh                 # Entry point
│   ├── Dockerfile             # Docker configuration
│   ├── config.yaml            # Add-on configuration
│   ├── README.md              # Add-on documentation
│   └── ...                    # Other add-on files
└── repository.json            # Repository configuration
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - See [LICENSE](argon-oled-addon/LICENSE) for details

## Credits

- Argon ONE OLED Display: Based on setup scripts from [Argon40](https://www.argon40.com/)
