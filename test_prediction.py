from app.utils.predict import predict
from app.utils.logger import log_prediction

# Simulated sensor input
sample = [6.7, 5.2]  # pH, temperature

result = predict(sample)

print("Prediction:", result)

log_prediction(sample, result)
print("Logged successfully ✅")