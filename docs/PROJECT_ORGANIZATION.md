# Holy Calculator - Project Organization Guide

**Last Updated**: November 28, 2025
**Status**: Phase 2 Complete, Code Cleaned Up

## 📁 Directory Structure

```
Holy_Calculator/
├── main.py                          # Main entry point (CLI interface)
├── main_OLD_PROTOTYPE.py            # Archived prototype code
├── requirements.txt                 # Python dependencies
├── .gitignore                       # Git exclusions
│
├── models/                          # LLM models (gitignored)
│   ├── base/                       # Original PyTorch models (12.9GB)
│   │   └── deepseek-math-7b-instruct/
│   └── quantized/                  # Quantized GGUF models
│       ├── deepseek-math-7b-f16.gguf    (12.88GB - intermediate)
│       ├── deepseek-math-7b-q4km.gguf   (3.93GB - FOR RASPBERRY PI!)
│       └── deepseek-math-7b-q5km.gguf   (4.6GB - higher accuracy)
│
├── llama.cpp/                       # llama.cpp repository (gitignored builds)
│   ├── llama-cli                   # Main inference binary
│   ├── llama-quantize              # Quantization binary
│   └── convert_hf_to_gguf.py       # Conversion script
│
├── scripts/                         # Python modules
│   ├── __init__.py
│   ├── cascade/                    # Cascade layer implementations
│   │   ├── __init__.py
│   │   ├── sympy_handler.py        # TODO: Phase 5
│   │   ├── wolfram_handler.py      # TODO: Phase 6
│   │   ├── llm_handler.py          # TODO: Phase 7
│   │   └── calculator_engine.py    # TODO: Phase 7 (orchestrator)
│   │
│   ├── monitoring/                 # Performance monitoring
│   │   ├── __init__.py
│   │   └── pi_monitor.py           # TODO: Phase 3
│   │
│   ├── testing/                    # Test suites
│   │   ├── __init__.py
│   │   ├── test_quantizations.py   # TODO: Phase 4
│   │   ├── test_sympy_handler.py   # TODO: Phase 5
│   │   ├── test_wolfram_handler.py # TODO: Phase 6
│   │   └── test_cascade.py         # TODO: Phase 7
│   │
│   ├── hardware/                   # Hardware interfaces
│   │   ├── __init__.py
│   │   ├── ti84_interface.py       # TODO: Phase 8
│   │   └── esp32_interface.py      # TODO: Phase 8
│   │
│   └── download_model.py           # Model download utility
│
├── data/                            # Test data and configuration
│   ├── test-cases/
│   │   └── math-problems.yaml      # TODO: Phase 3
│   └── wolfram_cache.json          # TODO: Phase 6 (API cache)
│
├── logs/                            # Test results and logs (gitignored)
│   ├── monitor_log.json
│   ├── quant_test_results.json
│   ├── detailed_inference_log.json
│   └── test-runs/
│       └── YYYYMMDD/
│
├── docs/                            # Documentation
│   ├── PROJECT_ORGANIZATION.md     # This file
│   ├── offline-pi-deployment-plan.md
│   ├── phase0-completion-summary.md
│   ├── phase1-summary.md
│   ├── quantization-stats.txt
│   └── quantization-comparison.txt
│
├── PROJECT_STATUS.md                # Current project status
├── README.md                        # Project overview
├── SESSION_SUMMARY.md               # Development session notes
├── WHERE_IS_EVERYTHING.md           # File location guide
└── test_model.py                    # Model integrity checker
```

## 🔄 Virtual Environments

### Current Setup (After Cleanup)
- **venv/** - Active virtual environment (not created yet - will do in next session)
- **calc_env/** - OLD, gitignored, safe to delete
- **main_calc_env/** - OLD, gitignored, safe to delete

### To Create Clean Environment
```bash
cd /Users/elhoyabembe/Documents/GitHub/Holy_Calculator
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 📦 Key Files by Phase

### Phase 0-2: Complete ✅
- `llama.cpp/` - Built and ready
- `models/quantized/deepseek-math-7b-q4km.gguf` - **THE MODEL** (3.93GB)
- `requirements.txt` - Updated and cleaned
- `docs/phase*.md` - Completion summaries

### Phase 3: Monitoring System
**Files to Create:**
- `scripts/monitoring/pi_monitor.py`
- `data/test-cases/math-problems.yaml`

**Tools Needed:**
- psutil (already in requirements.txt)
- System monitoring utilities

### Phase 4: Performance Testing
**Files to Create:**
- `scripts/testing/test_quantizations.py`
- `scripts/testing/compare_results.py`
- `logs/test-runs/YYYYMMDD/`

### Phase 5: SymPy Integration ⬅️ **RECOMMENDED NEXT**
**Files to Create:**
- `scripts/cascade/sympy_handler.py`
- `scripts/testing/test_sympy_handler.py`

**Dependencies:**
- sympy (already in requirements.txt)

### Phase 6: Wolfram Alpha Integration
**Files to Create:**
- `scripts/cascade/wolfram_handler.py`
- `scripts/testing/test_wolfram_handler.py`
- `~/.config/math-calculator/wolfram.conf` (API key)

**Dependencies:**
- requests (already in requirements.txt)
- Wolfram Alpha free API key (2000 queries/month)

### Phase 7: Cascade Integration
**Files to Create:**
- `scripts/cascade/llm_handler.py`
- `scripts/cascade/calculator_engine.py`
- `scripts/testing/test_cascade.py`
- Update `main.py` with cascade logic

### Phase 8: Hardware Integration
**Files to Create:**
- `scripts/hardware/ti84_interface.py`
- `scripts/hardware/esp32_interface.py`
- ESP32 firmware (MicroPython or Arduino)

**Dependencies:**
- pyserial (already in requirements.txt)
- TI-84 Plus CE hardware
- ESP32 Feather V2 hardware

## 🚀 Running the Project

### Current State (Phase 2 Complete)
```bash
# Test model integrity
python3 test_model.py

# View project status
cat PROJECT_STATUS.md

# Check directory structure
tree -L 2 -I 'venv|__pycache__|*.gguf|llama.cpp'
```

### After Phase 7 (Cascade Complete)
```bash
# Single query
python3 main.py --query "Solve for x: 2x + 5 = 13"

# Interactive mode
python3 main.py --interactive

# Run test suite
python3 main.py --test

# Enable Wolfram Alpha (requires API key and internet)
python3 main.py --query "Integrate sin(x) from 0 to pi" --enable-wolfram

# Specify different model
python3 main.py --query "Factor x^2 + 5x + 6" --model models/quantized/deepseek-math-7b-q5km.gguf
```

### After Phase 8 (Hardware Integration)
```bash
# Run with TI-84 interface
python3 main.py --interactive --hardware ti84

# Run with ESP32 wireless bridge
python3 main.py --interactive --hardware esp32
```

## 🧹 Cleanup Operations

### Safe to Delete (Already Gitignored)
```bash
# Old virtual environments
rm -rf calc_env/
rm -rf main_calc_env/

# Old pip cache (if needed to free space)
rm -rf ~/.cache/pip/

# Mac-specific
rm -rf **/.DS_Store
```

### Files to Keep
- `models/quantized/deepseek-math-7b-q4km.gguf` - **CRITICAL FOR PI**
- `models/quantized/deepseek-math-7b-q5km.gguf` - Backup/higher accuracy option
- `llama.cpp/llama-cli` - Inference binary
- `llama.cpp/llama-quantize` - For creating additional quantizations
- All `docs/` files
- `scripts/download_model.py` - For re-downloading if needed

### Safe to Delete After Transferring to Pi
```bash
# Original model (saves 12.9GB)
rm -rf models/base/deepseek-math-7b-instruct/

# Intermediate GGUF (saves 12.88GB)
rm models/quantized/deepseek-math-7b-f16.gguf

# Total space saved: ~26GB
```

## 🔐 Security and Secrets

### Files Containing Secrets (Gitignored)
- `~/.config/math-calculator/wolfram.conf` - Wolfram Alpha API key
- `.env` - Any environment variables (if used)
- `*.conf` - All configuration files with credentials

### Never Commit
- API keys
- WiFi passwords (in ESP32 firmware)
- Personal data
- Large model files (use .gitignore)

## 📊 Git Workflow

### Current Branch
- `main` - Primary development branch

### Recommended Git Usage
```bash
# Commit after each phase
git add .
git commit -m "Phase X complete: [description]"

# Current commits (example)
git log --oneline
# 14822c0 Phase 2 COMPLETE: Both quantizations ready and tested!
# 3d9b4fd Phase 2 complete: Model quantized and ready for Pi deployment
# ...
```

### Large Files Already Gitignored
- `*.gguf` - All model files
- `*.bin` - Binary files
- `models/` - Model directories
- `llama.cpp/` - Build artifacts
- `logs/` - Test logs

## 📱 Raspberry Pi Deployment

### Files to Transfer to Pi
1. **Critical:**
   - `models/quantized/deepseek-math-7b-q4km.gguf` (3.93GB)

2. **Important:**
   - `scripts/` directory (all Python code)
   - `requirements.txt`
   - `main.py`

3. **Optional:**
   - `docs/` (for reference)
   - `data/test-cases/` (for testing)

### Pi Setup Process
```bash
# On Raspberry Pi
cd ~
mkdir math-calculator
cd math-calculator

# Transfer files (via USB/SCP)
# Copy model file
# Copy scripts/
# Copy requirements.txt
# Copy main.py

# Install dependencies
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Build llama.cpp on Pi
git clone https://github.com/ggerganov/llama.cpp.git
cd llama.cpp
make LLAMA_OPENBLAS=1 LLAMA_NATIVE=1 -j4
cd ..

# Test
./llama.cpp/llama-cli -m models/quantized/deepseek-math-7b-q4km.gguf -p "Test" -n 1
```

## 🎯 Next Immediate Steps

1. **Clean up old virtual environments** (optional, saves disk space)
   ```bash
   rm -rf calc_env/ main_calc_env/
   ```

2. **Create fresh virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Start Phase 5: SymPy Integration**
   - Implement `scripts/cascade/sympy_handler.py`
   - Create test cases in `data/test-cases/math-problems.yaml`
   - Build test suite

4. **Test end-to-end**
   - Verify SymPy solves basic algebra
   - Measure performance
   - Document results

---

**Remember**: The core architecture is cascade-based to save battery and time. Most queries should be solved by SymPy (Layer 1) without ever hitting the LLM (Layer 3)!
