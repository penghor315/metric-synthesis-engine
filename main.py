# main.py
import logging
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables before anything else
load_dotenv()

from src.data_loader import load_data
from src.analysis import run_analysis
from src.visualization import generate_plots
from src.report_generator import generate_report
from src.evaluator import evaluate_report

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('reports/pipeline.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# File paths
DATA_PATH = "data/bmw_sales.csv"
REPORT_PATH = "reports/final_report.md"

def run_pipeline():
    try:
        logger.info("Starting BMW Sales Analysis Pipeline")

        # Load data
        logger.info(f"Loading data from {DATA_PATH}")
        df = load_data(DATA_PATH)

        # Run analysis
        logger.info("Running statistical analysis")
        analysis_payload = run_analysis(df)
        logger.info(f"Analysis complete. Total revenue: ${analysis_payload['metrics']['total_revenue']:,.0f}")

        # Generate plots
        logger.info("Generating visualizations")
        generate_plots(df)
        logger.info("Charts saved to reports/figures/")

        # Generate LLM report
        logger.info("Generating LLM report")
        report_text = generate_report(
            analysis_payload=analysis_payload,
            output_path=REPORT_PATH
        )
        logger.info(f"Report saved to {REPORT_PATH} ({len(report_text)} characters)")

        # Evaluate report
        logger.info("Evaluating report quality")
        evaluation = evaluate_report(
            report_text,
            insights=analysis_payload["insights"]
        )
        logger.info(f"Evaluation Score: {evaluation['score']}")
        if evaluation['score'] < 0.7:
            logger.warning("Report quality below threshold")

        # Print summary
        print("\n" + "="*50)
        print("PIPELINE COMPLETE")
        print("="*50)
        print(f"Report: {REPORT_PATH}")
        print(f"Figures: reports/figures/")
        print(f"Quality Score: {evaluation['score']}/1.0")
        print("="*50)

    except Exception as e:
        logger.error(f"Pipeline failed: {e}", exc_info=True)
        raise


# For script execution
if __name__ == "__main__":
    run_pipeline()
