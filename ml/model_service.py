import onnxruntime as ort
import numpy as np

class AnomalyDetectionService:
    def __init__(self, model_path: str):
        self.session = ort.InferenceSession(
            model_path,
            providers=["CPUExecutionProvider"]
        )

        self.input_name = self.session.get_inputs()[0].name
        self.output_name = self.session.get_outputs()[0].name

        print("✅ ONNX model loaded")

    def predict(self, features: dict):
        x = np.array([list(features.values())], dtype=np.float32)

        score = self.session.run(
            [self.output_name],
            {self.input_name: x}
        )[0][0]

        return {
            "anomaly_score": float(score),
            "is_anomaly": score < 0
        }
