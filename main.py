from src.ingestion.log_reader import read_log_head
from src.ingestion.log_parser import parse_log_lines
from src.features.event_features import extract_block_id, extract_event_type
from src.features.windowing import create_time_windows
from src.features.structural_features import add_structural_features
from src.models.isolation_forest import run_isolation_forest
import mlflow
import mlflow.sklearn

def run_pipeline(log_path: str, n_lines: int):
    # Step 1: Read logs
    logs = read_log_head(log_path, n_lines)
    print(f"Successfully read {len(logs)} log lines.")

    # Step 2: Parse logs
    df = parse_log_lines(logs)
    print(f"Parsed logs into DataFrame with shape: {df.shape}")

    # Step 3: Extract block ID
    df = extract_block_id(df)
    print("Block ID extracted.")

    # Step 4: Extract event type
    df = extract_event_type(df)
    print("Event type extracted.")
    print(df.shape)

        # Step 5: Create time windows
    window_df = create_time_windows(df)
    print(f"Windowed DataFrame shape: {window_df.shape}")

    # Step 6: Add structural features
    window_df = add_structural_features(window_df)
    print(f"After structural features shape: {window_df.shape}")

        # Step 7: Train Isolation Forest
    feature_columns = [col for col in window_df.columns if col not in ["timestamp"]]  # adjust if needed
    
    mlflow.set_experiment("hdfs-log-anomaly-detection")

    with mlflow.start_run():

        # Log parameters
        mlflow.log_param("contamination", 0.05)
        mlflow.log_param("random_state", 42)

        # Step 7: Train Isolation Forest
        feature_columns = [col for col in window_df.columns if col not in ["timestamp"]]

        model_df, model = run_isolation_forest(
            df=window_df,
            feature_columns=feature_columns,
            contamination=0.05,
            random_state=42
        )

        print("Isolation Forest model trained.")
        print(f"Anomalies detected: {model_df['is_anomaly'].value_counts().to_dict()}")

        # Log metrics
        anomaly_ratio = (model_df["is_anomaly"] == -1).mean()
        mean_score = model_df["anomaly_score"].mean()

        mlflow.log_metric("anomaly_ratio", anomaly_ratio)
        mlflow.log_metric("mean_anomaly_score", mean_score)

        print(f"Anomaly Ratio: {anomaly_ratio:.4f}")
        print(f"Mean Anomaly Score: {mean_score:.4f}")

        mlflow.sklearn.log_model(model, "isolation_forest_model")

    print("Isolation Forest model trained.")
    print(f"Anomalies detected: {model_df['is_anomaly'].value_counts().to_dict()}")

    anomaly_ratio = (model_df["is_anomaly"] == -1).mean()
    mean_score = model_df["anomaly_score"].mean()

    print(f"Anomaly Ratio: {anomaly_ratio:.4f}")
    print(f"Mean Anomaly Score: {mean_score:.4f}")


    return model_df, model

def main():
    print("Starting HDFS Log Anomaly Detection Pipeline...")

    log_path = "data/raw/HDFS_2k.log"
    n_lines = 100

    model_df, model = run_pipeline(log_path, n_lines)


if __name__ == "__main__":
    main()
