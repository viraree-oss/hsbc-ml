import tensorflow as tf

try:
    # Disable all GPUS
            tf.config.set_visible_devices([], 'GPU')
            visible_devices = tf.config.get_visible_devices()
            for device in visible_devices:
                assert device.device_type != 'GPU'
except:
    # Invalid device or cannot modify virtual devices once initialized.
           pass

# Create TensorFlow object called hello_constant
msg= tf.constant('Hello World!')
print(msg)
