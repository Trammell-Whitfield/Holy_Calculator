# Math-Enhanced LLM Calculator

A portable, battery-powered mathematical problem-solving device with cascading fallback architecture.

## Architecture

**Cascade Layers:**
1. **SymPy** - Fast symbolic mathematics (local)
2. **Wolfram Alpha** - Comprehensive math engine (API)
3. **DeepSeek-Math-7B-Instruct** - LLM fallback (local)

## Target Specifications

- **Hardware**: Raspberry Pi 5, TI-84 Plus CE, ESP32 Feather V2
- **Battery Life**: 6-8 hours with 5000mAh power bank
- **LLM Performance**: 1-3 tokens/sec for inference
- **Accuracy**: >95% on basic algebra

## Development Workflow

1. **Mac Development** (Phases 0-7): Build cascade logic
2. **Pi Deployment** (Phase 8+): Hardware integration
3. **C++ Optimization** (Optional): 5-10% speedup on critical paths

## Project Structure

```
math-calculator-project/
├── models/              # LLM models (gitignored)
│   ├── base/           # Original models
│   └── quantized/      # Quantized GGUF models
├── scripts/
│   ├── cascade/        # Cascade orchestration
│   ├── monitoring/     # Performance monitoring
│   └── testing/        # Test suites
├── data/
│   └── test-cases/     # Mathematical test problems
├── logs/               # Test results and logs
└── docs/               # Documentation
```

## Quick Start

### Phase 0: Environment Setup

```bash
cd /Users/elhoyabembe/math-calculator-project
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
```

### Phase 1: Install Dependencies

```bash
pip install psutil numpy sympy requests huggingface-hub pyyaml
```

### Phase 2: Clone and Build llama.cpp

```bash
git clone https://github.com/ggerganov/llama.cpp.git
cd llama.cpp
make
```

## Current Status

- **Phase**: 0 - Environment Verification
- **Platform**: macOS (Apple Silicon)
- **Next Steps**: Install Python dependencies

## License

Independent Study Project
