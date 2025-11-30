#!/usr/bin/env python3
"""
Holy Calculator - Math-Enhanced LLM Calculator
Main entry point for the cascading math solver system.

Architecture:
    Layer 1: SymPy (fast, offline symbolic math)
    Layer 2: Wolfram Alpha (comprehensive, online API)
    Layer 3: DeepSeek-Math-7B-Instruct (LLM fallback, offline)

Usage:
    python main.py --query "Solve for x: 2x + 5 = 13"
    python main.py --interactive
    python main.py --test
"""

import argparse
import logging
import sys
from pathlib import Path

# Add scripts to path
sys.path.insert(0, str(Path(__file__).parent / 'scripts'))

# Configure logging
def setup_logging(verbose: bool = False):
    """Configure logging based on verbosity level."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    return logging.getLogger(__name__)

def validate_model_path(model_path: str) -> Path:
    """Validate that the model file exists and return as Path object."""
    path = Path(model_path)
    if not path.exists():
        raise FileNotFoundError(
            f"Model file not found: {model_path}\n"
            f"Available models should be in 'models/quantized/' directory.\n"
            f"Run quantization first if you haven't already."
        )
    if not path.suffix == '.gguf':
        raise ValueError(f"Model must be in GGUF format, got: {path.suffix}")
    return path


def get_default_model() -> str:
    """Find the best available quantized model."""
    quantized_dir = Path(__file__).parent / 'models' / 'quantized'

    # Prefer Q5_K_M over Q4_K_M for better quality
    preferred_models = [
        'deepseek-math-7b-q5km.gguf',
        'deepseek-math-7b-q4km.gguf',
    ]

    for model_name in preferred_models:
        model_path = quantized_dir / model_name
        if model_path.exists():
            return str(model_path)

    # If no preferred models found, return the default path (will fail validation later)
    return str(quantized_dir / 'deepseek-math-7b-q4km.gguf')


def main():
    parser = argparse.ArgumentParser(
        description='Holy Calculator - Math-Enhanced LLM Calculator',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --query "What is the derivative of x^2 + 3x + 2?"
  %(prog)s --interactive
  %(prog)s --test --verbose
  %(prog)s --query "Solve 2x + 5 = 13" --model models/quantized/deepseek-math-7b-q5km.gguf
        """
    )
    parser.add_argument(
        '--query', '-q',
        type=str,
        help='Mathematical query to solve'
    )
    parser.add_argument(
        '--interactive', '-i',
        action='store_true',
        help='Run in interactive mode'
    )
    parser.add_argument(
        '--test', '-t',
        action='store_true',
        help='Run test suite'
    )
    parser.add_argument(
        '--enable-wolfram',
        action='store_true',
        help='Enable Wolfram Alpha layer (requires API key and internet)'
    )
    parser.add_argument(
        '--model',
        type=str,
        default=None,
        help='Path to LLM model (GGUF format). Auto-detects if not specified.'
    )
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose logging'
    )

    args = parser.parse_args()

    # Setup logging first
    logger = setup_logging(args.verbose)

    # Validate arguments
    if not any([args.query, args.interactive, args.test]):
        parser.print_help()
        logger.error("Must specify --query, --interactive, or --test")
        sys.exit(1)

    # Determine and validate model path
    model_path = args.model if args.model else get_default_model()
    logger.debug(f"Using model: {model_path}")

    try:
        model_path = validate_model_path(model_path)
        logger.info(f"Model validated: {model_path.name}")
    except (FileNotFoundError, ValueError) as e:
        logger.error(str(e))
        sys.exit(2)

    # TODO: Import cascade engine when Phase 7 is complete
    # from cascade.calculator_engine import CalculatorEngine

    if args.test:
        logger.warning("Test mode not yet implemented - complete Phase 10 first")
        logger.info("Planned test suite will include:")
        logger.info("  - SymPy layer tests")
        logger.info("  - Wolfram Alpha integration tests")
        logger.info("  - LLM inference tests")
        logger.info("  - End-to-end cascade tests")
        return 0  # Not an error, just not implemented yet

    if args.interactive:
        logger.warning("Interactive mode not yet implemented - complete Phase 7 first")
        logger.info("Planned interactive features:")
        logger.info("  - REPL-style math query interface")
        logger.info("  - History and context preservation")
        logger.info("  - Multi-step problem solving")
        return 0

    if args.query:
        logger.warning("Query mode not yet implemented - complete Phase 7 first")
        logger.info(f"Your query: {args.query}")
        logger.info("Next steps:")
        logger.info("  1. Implement cascade/calculator_engine.py")
        logger.info("  2. Integrate SymPy, Wolfram, and LLM layers")
        logger.info("  3. Add result formatting and error handling")
        return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
        sys.exit(130)  # Standard exit code for SIGINT
    except Exception as e:
        logging.error(f"Unexpected error: {e}", exc_info=True)
        sys.exit(1)
