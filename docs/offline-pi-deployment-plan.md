# Offline Raspberry Pi Deployment Plan

## Challenge: Operating Without WiFi

You've identified the key challenge: **The Pi must work completely offline after initial setup**.

## Solution Architecture

### Storage Requirements on Pi

| Component | Size | Required? | Notes |
|-----------|------|-----------|-------|
| Base Model (FP16) | ~13-15 GB | ❌ NO | Only needed for quantization |
| Quantized Model (Q4_K_M) | ~4.0 GB | ✅ YES | This is what runs on Pi |
| Quantized Model (Q5_K_M) | ~4.8 GB | ⚠️  OPTIONAL | Backup if Q4 accuracy insufficient |
| llama.cpp binaries | ~50 MB | ✅ YES | Pre-compiled for ARM64 |
| Python dependencies | ~200 MB | ✅ YES | SymPy, NumPy, etc. |
| Project code | ~5 MB | ✅ YES | Cascade logic, handlers |
| **TOTAL (minimum)** | **~4.3 GB** | | **Fits on 8GB+ SD card** |

### Offline Operation Cascade

```
User Query
    ↓
[SymPy - 100% Offline]  ← Handles ~40-60% of queries
    ↓ (if fails)
[Wolfram Alpha - Needs Internet]  ← Optional layer
    ↓ (if fails OR offline)
[DeepSeek LLM - 100% Offline]  ← Handles remaining queries
    ↓
Return Answer
```

**Key Insight**: With SymPy + LLM, you can operate **100% offline** and still handle most queries!

### Deployment Workflow

#### Phase A: Mac Development (Current)
1. Download base model: `deepseek-math-7b-instruct` (~15GB)
2. Quantize to Q4_K_M: ~4.0GB
3. Quantize to Q5_K_M: ~4.8GB (optional)
4. Test both quantizations
5. Select best one based on:
   - Accuracy (must solve basic algebra correctly)
   - Speed (must achieve 1-3 tok/s on Pi)
   - Size (smaller = more SD card space)

#### Phase B: Prepare for Pi Transfer
1. **Keep on Mac**:
   - Base model (for re-quantization if needed)
   - Full development environment

2. **Transfer to Pi** (via USB drive or one-time WiFi):
   - Selected quantized `.gguf` file (~4-5GB)
   - llama.cpp compiled for Pi (or source to compile)
   - Python project code
   - Python dependencies (via `requirements.txt`)

#### Phase C: Pi Initial Setup (One-Time WiFi)
```bash
# On Raspberry Pi (one-time setup with internet)
sudo apt update && sudo apt upgrade -y
sudo apt install -y build-essential cmake git python3-dev python3-pip

# Clone llama.cpp and build for Pi
git clone https://github.com/ggerganov/llama.cpp
cd llama.cpp
make LLAMA_OPENBLAS=1 -j4

# Install Python dependencies
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### Phase D: Copy Model to Pi (Offline Transfer)
```bash
# Option 1: USB drive
cp /media/usb/deepseek-math-7b-q4km.gguf ~/math-calculator/models/

# Option 2: SCP (one-time WiFi)
scp deepseek-math-7b-q4km.gguf pi@raspberrypi.local:~/math-calculator/models/

# Option 3: SD card direct copy
# Before booting Pi, mount SD card on Mac and copy file
```

#### Phase E: Verify Offline Operation
```bash
# Disconnect WiFi
sudo rfkill block wifi

# Test cascade system
python3 test_cascade.py --model models/deepseek-math-7b-q4km.gguf

# Expected results:
# - SymPy queries: < 1 second (offline)
# - Wolfram queries: timeout/skip (no internet)
# - LLM queries: 3-5 minutes for complex problems (offline)
```

### Optimizations for Offline Pi Operation

#### 1. Aggressive SymPy First-Pass
- Route 80% of queries to SymPy before trying LLM
- SymPy is instant and offline
- Reduces battery drain significantly

#### 2. LLM Prompt Optimization
- Use shorter prompts (save tokens)
- Pre-load model at startup (avoid reload overhead)
- Keep model in RAM (no disk I/O during inference)

#### 3. Caching Strategy
```python
# Cache LLM results locally
CACHE_FILE = "~/.cache/math-calculator/llm-cache.json"

def solve_with_cache(query):
    # Check local cache first
    if query in cache:
        return cache[query]  # Instant response

    # Solve with LLM
    result = llm.solve(query)

    # Save to cache
    cache[query] = result
    save_cache()

    return result
```

#### 4. Wolfram Fallback Strategy
```python
def solve_query(query):
    # Layer 1: SymPy (always available offline)
    result = sympy_handler.solve(query)
    if result:
        return result, "sympy"

    # Layer 2: Check if WiFi available
    if has_internet():
        result = wolfram_handler.solve(query)
        if result:
            return result, "wolfram"
    else:
        print("[INFO] Skipping Wolfram (offline)")

    # Layer 3: LLM (always available offline)
    result = llm_handler.solve(query)
    return result, "llm"
```

## Testing Offline Operation

### Test Scenarios

1. **Full Offline** (realistic field use):
   - Disconnect WiFi completely
   - Run test suite
   - Verify SymPy + LLM handle all queries

2. **Partial Offline** (home use):
   - WiFi available but rate-limited
   - Wolfram used sparingly
   - Verify cascade works correctly

3. **Battery Life Test**:
   - Offline operation only
   - Measure Wh per query:
     - SymPy: ~0.01 Wh (negligible)
     - LLM: ~2-3 Wh per query
   - Target: 50-100 LLM queries per charge (6-8 hours)

## SD Card Recommendations

| SD Card Size | Recommended? | Notes |
|--------------|--------------|-------|
| 8 GB | ❌ Too small | OS alone uses ~4GB |
| 16 GB | ⚠️  Minimum | ~7GB free after OS + model |
| 32 GB | ✅ **Recommended** | Plenty of space for logs, cache |
| 64 GB+ | ✅ Ideal | Room for multiple quantizations |

## Future: Fully Self-Contained

**Ultimate goal**: Pi + SD card + battery = complete standalone system

No dependencies on:
- ❌ Internet connectivity
- ❌ Cloud services
- ❌ External computers

Only requirements:
- ✅ 5000mAh power bank
- ✅ TI-84 calculator (input/output)
- ✅ User's math problems

## Summary: What Gets Stored on Pi

```
Raspberry Pi SD Card Layout:
├── /boot/                          # Pi OS
├── /home/pi/
│   └── math-calculator/
│       ├── models/
│       │   └── deepseek-math-7b-q4km.gguf    # 4.0 GB ← THE KEY FILE
│       ├── llama.cpp/
│       │   └── build/bin/llama-cli           # Inference engine
│       ├── scripts/
│       │   ├── cascade/            # SymPy, LLM handlers
│       │   └── hardware/           # TI-84 interface
│       ├── venv/                   # Python dependencies
│       └── data/
│           └── llm-cache.json      # Response cache (grows over time)
```

**Critical File**: `deepseek-math-7b-q4km.gguf` - This single 4GB file is what makes offline LLM operation possible!
