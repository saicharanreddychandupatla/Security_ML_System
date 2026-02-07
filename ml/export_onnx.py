from skl2onnx import convert_sklearn
from skl2onnx.common.data_types import FloatTensorType
import joblib

model = joblib.load("ml/models/anomaly_v1.joblib")

initial_type = [("input", FloatTensorType([None, model.n_features_in_]))]

onnx_model = convert_sklearn(
    model,
    initial_types=initial_type,
    target_opset={
        "": 13,            # core ONNX ops
        "ai.onnx.ml": 3    # ML ops (IMPORTANT)
    }
)

with open("ml/models/anomaly_v1.onnx", "wb") as f:
    f.write(onnx_model.SerializeToString())

print(" ONNX model exported successfully")
