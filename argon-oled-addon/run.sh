#!/usr/bin/with-contenv bashio
# ==============================================================================
# Home Assistant Add-on: Argon ONE OLED Display
# Runs the Argon ONE OLED display service
# ==============================================================================

bashio::log.info "Starting Argon ONE OLED Display Add-on..."

# Parse configuration
TEMP_UNIT=$(bashio::config 'temp_unit')
SWITCH_DURATION=$(bashio::config 'switch_duration')
# Build the screen rotation from the per-screen switches (fixed order)
SCREEN_LIST=""
for screen in hastatus clock cpu storage ram temp fan ip; do
    if bashio::config.true "screens.${screen}"; then
        SCREEN_LIST="${SCREEN_LIST} ${screen}"
    fi
done
SCREEN_LIST="${SCREEN_LIST# }"
if [ -z "${SCREEN_LIST}" ]; then
    bashio::log.warning "All screens are switched off, showing the clock"
    SCREEN_LIST="clock"
fi
DEBUG_LOGGING=$(bashio::config 'debug_logging')
DISPLAY_ROTATION=$(bashio::config 'display_rotation')

# Get addon version from config.yaml
ADDON_VERSION=$(bashio::addon.version)

# Log configuration
bashio::log.info "Temperature unit: ${TEMP_UNIT}"
bashio::log.info "Screen switch duration: ${SWITCH_DURATION}s"
bashio::log.info "Screen list: ${SCREEN_LIST}"
bashio::log.info "Debug logging: ${DEBUG_LOGGING}"
bashio::log.info "Display rotation: ${DISPLAY_ROTATION}°"
bashio::log.info "Addon version: ${ADDON_VERSION}"

# Check if I2C device is available
if [ ! -c /dev/i2c-1 ]; then
    bashio::log.warning "I2C device not found at /dev/i2c-1"
    bashio::log.warning "Make sure I2C is enabled on your Raspberry Pi"
    bashio::log.warning "Trying to detect available I2C devices..."
    ls -la /dev/i2c-* 2>/dev/null || bashio::log.error "No I2C devices found!"
fi

# Export configuration as environment variables for Python script
export TEMP_UNIT="${TEMP_UNIT}"
export SWITCH_DURATION="${SWITCH_DURATION}"
export SCREEN_LIST="${SCREEN_LIST}"
export DEBUG_LOGGING="${DEBUG_LOGGING}"
export DISPLAY_ROTATION="${DISPLAY_ROTATION}"
export ADDON_VERSION="${ADDON_VERSION}"

# Run the OLED display script
bashio::log.info "Starting OLED display service..."
exec python3 /argon_oled.py
