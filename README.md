# Holy Calculator

A portable, battery-powered mathematical problem-solving device with intelligent cascading architecture.

## Overview

Holy Calculator uses a 3-layer cascade system that automatically routes math queries to the best solver:
- **Layer 1 (SymPy)**: Fast symbolic math - solves 40-50% of queries in <1 second
- **Layer 2 (Wolfram Alpha)**: Comprehensive math engine - handles 90%+ of queries (requires API key)
- **Layer 3 (LLM)**: Advanced reasoning fallback using **Qwen2.5-Math-7B-Instruct** - tackles word problems, proofs, and conceptual explanations

## Key Features

- **Intelligent Routing**: Automatically selects the fastest appropriate solver
- **Offline Capable**: Layers 1 and 3 work without internet
- **High Accuracy**: 92.9% success rate on SymPy layer, 83%+ on LLM layer
- **Optimized for Raspberry Pi 5**: Quantized models (Q4_K_M/Q5_K_M) fit in 8-16GB RAM
- **Fast Response**: Average <1s for algebra, <5s for complex reasoning

## Architecture

### Cascade Layers

1. **SymPy** (Layer 1) - Fast symbolic mathematics (local)
   - Algebra, calculus, simplification, equation solving
   - Response time: 0.005s average
   - Coverage: ~45% of queries

2. **Wolfram Alpha** (Layer 2) - Comprehensive math engine (API)
   - Advanced mathematics, step-by-step solutions
   - Requires API key and internet connection
   - Coverage: ~90% of queries (when enabled)

3. **Qwen2.5-Math-7B-Instruct** (Layer 3) - LLM fallback (local)
   - Mathematical reasoning, proofs, word problems
   - Response time: 5-15s depending on complexity
   - Accuracy: 83.6% on MATH benchmark (CoT), 91.6% on GSM8K
   - Quantization: Q5_K_M (5.1GB, best quality) or Q4_K_M (4.4GB, faster)

### Hardware Specifications

- **Primary Target**: Raspberry Pi 5 (16GB recommended, 8GB minimum)
- **Secondary Targets**: TI-84 Plus CE interface, ESP32 wireless bridge
- **Battery Life**: 6-8 hours with 5000mAh power bank
- **LLM Performance**: 1-3 tokens/sec for inference

## Quick Start

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/Holy_Calculator.git
cd Holy_Calculator

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4. Verify llama.cpp is built
cd llama.cpp
make  # or use cmake if on different platform
cd ..
```

### Download and Setup LLM Model

```bash
# Option 1: Download Qwen2.5-Math (recommended)
cd models/base
git lfs install
git clone https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct
cd ../..

# Option 2: Use model comparison tool to evaluate both models
# See QUICKSTART_MODEL_COMPARISON.md for details

# Convert to GGUF format
cd llama.cpp
python convert_hf_to_gguf.py \
  ../models/base/Qwen2.5-Math-7B-Instruct \
  --outtype f16 \
  --outfile ../models/quantized/qwen2.5-math-7b-instruct-f16.gguf

# Quantize (choose one based on your hardware)
# For 16GB RAM (best quality):
./build/bin/llama-quantize \
  ../models/quantized/qwen2.5-math-7b-instruct-f16.gguf \
  ../models/quantized/qwen2.5-math-7b-instruct-q5km.gguf \
  Q5_K_M

# For 8GB RAM (faster):
./build/bin/llama-quantize \
  ../models/quantized/qwen2.5-math-7b-instruct-f16.gguf \
  ../models/quantized/qwen2.5-math-7b-instruct-q4km.gguf \
  Q4_K_M

cd ..
```

### Basic Usage

```bash
# Single query mode
python main.py --query "Solve for x: 2x + 5 = 13"

# Interactive mode
python main.py --interactive

# Run test suite
python main.py --test

# Enable Wolfram Alpha layer (requires API key in .env)
python main.py --query "Integrate x^2 from 0 to 5" --enable-wolfram

# Verbose mode (shows cascade decisions)
python main.py --query "Derivative of x^3 + 2x" --verbose
```

## Project Structure

```
Holy_Calculator/
├── main.py              # Main entry point
├── requirements.txt     # Python dependencies
├── .env                 # API keys (Wolfram Alpha)
├── models/
│   ├── base/           # Original models from HuggingFace
│   └── quantized/      # Quantized GGUF models (gitignored)
├── scripts/
│   ├── cascade/        # Cascade orchestration
│   │   ├── calculator_engine.py
│   │   ├── sympy_handler.py
│   │   ├── wolfram_handler.py
│   │   └── llm_handler.py
│   ├── monitoring/     # Performance monitoring
│   ├── testing/        # Test suites
│   │   ├── test_sympy_handler.py
│   │   └── compare_llm_models.py
│   └── hardware/       # Hardware integration (future)
├── data/
│   └── test-cases/     # Mathematical test problems (YAML)
├── logs/               # Test results and performance logs
└── docs/               # Comprehensive documentation
    ├── phase5-summary.md
    ├── phase6-summary.md
    ├── phase7-summary.md
    ├── phase7.5-model-comparison-summary.md
    ├── model-comparison-plan.md
    └── INDEPENDENT_STUDY_REPORT.md
```

## Development Status

### Completed Phases ✅

- **Phase 0-2**: Environment setup, llama.cpp build, model acquisition
- **Phase 5**: SymPy integration (92.9% test success rate)
- **Phase 6**: Wolfram Alpha integration (API handler, rate limiting)
- **Phase 7**: Full cascade integration and testing
- **Phase 7.5**: LLM model comparison (Qwen2.5-Math selected over DeepSeek-Math)

### Current Phase 🟡

- **Phase 8**: Hardware integration (Raspberry Pi 5, TI-84 Plus CE)

### Future Phases 📋

- **Phase 9**: User interface improvements
- **Phase 10**: Battery optimization
- **Phase 11**: Comprehensive testing
- **Phase 12**: Documentation
- **Phase 13**: Deployment and packaging

## Performance Metrics

### Layer Performance

| Layer | Success Rate | Avg Response Time | Coverage |
|-------|--------------|-------------------|----------|
| SymPy | 92.9% | 0.005s | ~45% |
| Wolfram | ~95% | 1-3s | ~90% |
| LLM (Qwen2.5-Math) | 83.6% (MATH) / 91.6% (GSM8K) | 5-15s | 100% |

### Model Comparison (Phase 7.5)

| Model | MATH Score | GSM8K | Context | Size (Q4_K_M) |
|-------|-----------|-------|---------|---------------|
| Qwen2.5-Math-7B-Instruct | 83.6% | 91.6% | 32k | 4.4GB |
| DeepSeek-Math-7B-Instruct | ~55% | ~82% | 16k | 3.9GB |

**Winner**: Qwen2.5-Math (+28% accuracy on MATH benchmark)

## Configuration

### Wolfram Alpha Setup (Optional)

```bash
# 1. Get API key from https://developer.wolframalpha.com/
# 2. Create .env file in project root
echo "WOLFRAM_ALPHA_APP_ID=your_api_key_here" > .env

# 3. Enable Wolfram layer when running
python main.py --query "Your query" --enable-wolfram
```

### Model Selection

The system auto-detects models in this priority order:
1. `qwen2.5-math-7b-instruct-q5km.gguf` (best quality)
2. `qwen2.5-math-7b-instruct-q4km.gguf` (faster)
3. `deepseek-math-7b-q5km.gguf` (fallback)
4. `deepseek-math-7b-q4km.gguf` (fallback)

Override with `--model` flag:
```bash
python main.py --query "Solve x^2 = 4" --model models/quantized/custom-model.gguf
```

## Current Status

- **Phase**: 7.5 Complete (Model Comparison) → Phase 8 (Hardware Integration)
- **Platform**: macOS (Apple Silicon) - Development / Raspberry Pi 5 - Target
- **Model**: Qwen2.5-Math-7B-Instruct (Q5_K_M preferred)
- **System Accuracy**: ~95% overall (with all layers enabled)

## License

Independent Study Project
