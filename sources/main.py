from machine import Pin, I2C
import ssd1306
import network
import urequests
import time

i2c = I2C(1, scl=Pin(22), sda=Pin(21))
print("Scan:", i2c.scan())  # expect [60]

oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)

oled.fill(0)
oled.text("Hello ESP32!", 0, 0)
#oled.text("SSD1306 working", 0, 10)
oled.show()


# simple animation
#for i in range(20):
#    oled.scroll(1, 0)
#    oled.show()
#   time.sleep(0.05)




# dht
import dht

# Wi-Fi credentials
ssid = "Homespot_2.4"
password = "38ps47im"

# Telegram bot details
bot_token = "8321327747:AAHPzTktNYOnvyNi2AoeuhGZn_air30ofCQ"
chat_id = "459843144"  # "459843144" -1002420020061
sush_id = "1811919609"
chat_list = [chat_id, sush_id]
message = "Your heterosexuality has been revoked. You are gay now!"

# Connect to Wi-Fi
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(ssid, password)
print("Connecting to Wi-Fi...")
while not wlan.isconnected():
    time.sleep(0.5)
print("Connected:", wlan.ifconfig())

# Setup GPIO14 with no internal pull
#button = Pin(14, Pin.IN)
# dht
dht_pin = Pin(15)
dht_sensor = dht.DHT22(dht_pin)


# Telegram function
def send_telegram(msg, id_receive):
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage?chat_id={id_receive}&text={msg}"
    try:
        response = urequests.get(url)
        print("Message sent:", response.text)
        response.close()
    except Exception as e:
        print("Error:", e)

counter = 0
timer = 0
# Main loop
while True:
    try:
        dht_sensor.measure()
        temperature_celsius = dht_sensor.temperature()
        humidity_percent = dht_sensor.humidity()
        temp = "Temp: {:.2f} *C".format(temperature_celsius)
        hum = "Humidity: {:.2f} %".format(humidity_percent)
        counter += 1
        print("quack", counter)
        if temperature_celsius >= 24:
            for i in range(0, len(chat_list)):
                print(i)
                message = temp
                send_telegram(message, chat_list[i])
                message = hum
                send_telegram(message, chat_list[i])
                send_telegram("Open up the window!", chat_list[i])
        oled.fill(0)
        oled.text(temp, 0, 0)
        oled.text(hum, 0, 32)
        oled.show()

        print("Temperature: {:.2f} *C".format(temperature_celsius))
        print("Humidity: {:2f} %".format(humidity_percent))
        time.sleep(600)
    except Exception as e:
        print("Error reading DHT22:", str(e))

    #while button.value() == 1:
    #    time.sleep(0.1)  # Wait until released (so only one message per press)
