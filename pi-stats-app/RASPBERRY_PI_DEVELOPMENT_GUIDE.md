# Raspberry Pi Development Guide

Complete guide for developing on your Raspberry Pi, including SSH workflows, Next.js setup, and internet hosting.

## Table of Contents
- [Development Workflows](#development-workflows)
- [Next.js Setup (Alternative Approach)](#nextjs-setup-alternative-approach)
- [Internet Hosting with Cloudflare Tunnel](#internet-hosting-with-cloudflare-tunnel)

---

## Development Workflows

Choose the workflow that best fits your project needs:

### 1. Write Code Locally & Copy to Pi (Basic)

Best for: Simple projects without Pi-specific features

```bash
# Create your code file
touch codefile.js

# Copy to Raspberry Pi
scp codefile.js raspberrypi.local:~/
```

**Pros:** Fast iteration on your laptop
**Cons:** Can't test Pi-specific code (GPIO, hardware interfaces, etc.)

### 2. Use Docker Container (Intermediate)

Best for: Projects that need Pi environment but want local development

```bash
# Use a Pi-compatible Docker image
docker run --platform linux/arm64 -v $(pwd):/app node:20

# Or run Docker directly on the Pi
```

**Pros:** Run and compile as if on the Pi, test before deploying
**Cons:** Requires Docker setup, still can't access actual hardware

### 3. Code Directly on Pi via SSH (Recommended)

Best for: Full Pi development with hardware access

#### Option A: Vim on the Pi
```bash
ssh pi@raspberrypi.local
vim myfile.js
```

#### Option B: VSCode Remote-SSH (Best Option)

1. Install the **Remote-SSH** extension in VSCode
2. Press `F1` and select "Remote-SSH: Connect to Host"
3. Enter: `pi@raspberrypi.local`
4. Enter your password
5. Open your project folder

**Pros:** Full VSCode experience, access to all Pi features, real-time testing
**Cons:** Requires stable network connection

---

## Next.js Setup (Alternative Approach)

If you want to rebuild your stats app using Next.js instead of React + Flask:

### Step 1: Install Node.js on Raspberry Pi

```bash
# Install nvm (Node Version Manager)
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.7/install.sh | bash

# Restart terminal or run:
source ~/.bashrc

# Install Node.js 20
nvm install 20

# Verify installation
node -v  # should print v20.x.x
npm -v   # should print 10.x.x
```

### Step 2: Create Next.js Project

```bash
# Create new Next.js app
npx create-next-app@latest pi-stats-nextjs

# Follow the prompts:
# - TypeScript: Yes
# - ESLint: Yes
# - Tailwind CSS: Yes
# - src/ directory: Yes
# - App Router: Yes
# - Import alias: Yes (@/*)
```

### Step 3: Add shadcn/ui Components

```bash
cd pi-stats-nextjs

# Initialize shadcn
npx shadcn-ui@latest init

# Add Card and Progress components
npx shadcn-ui@latest add card progress
```

### Step 4: Create Stats Page

Create `src/app/stats/page.tsx`:

```typescript
import { getSystemDetails } from "@/lib/system";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Progress } from "@/components/ui/progress";

export default async function Home() {
  const systemInfo = await getSystemDetails();

  return (
    <main className="min-h-screen bg-background flex flex-col items-center justify-center p-6">
      <h1 className="text-3xl font-bold mb-6 text-foreground">Raspberry Pi</h1>

      <Card className="w-full max-w-md">
        <CardHeader>
          <CardTitle>System Information</CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="space-y-2">
            {[
              ["Hostname", systemInfo.os.hostname()],
              ["Platform", systemInfo.os.platform()],
              ["Architecture", systemInfo.os.arch()],
              ["CPU Temperature", `${systemInfo.cpuTemp.toFixed(1)}°C`],
            ].map(([label, value]) => (
              <div key={label} className="flex justify-between text-sm">
                <span className="text-muted-foreground">{label}:</span>
                <span className="text-foreground font-medium">{value}</span>
              </div>
            ))}
          </div>

          <div className="space-y-2">
            <h3 className="text-lg font-semibold text-foreground">CPU Usage</h3>
            {systemInfo.cpuUsage.map((usage, index) => (
              <div key={index} className="space-y-1">
                <div className="flex justify-between text-sm text-muted-foreground">
                  <span>Core {index}</span>
                  <span>{usage}%</span>
                </div>
                <Progress value={parseFloat(usage)} className="h-2" />
              </div>
            ))}
          </div>

          <div className="space-y-2">
            <h3 className="text-lg font-semibold text-foreground">Memory Usage</h3>
            <div className="flex justify-between text-sm text-muted-foreground">
              <span>Used</span>
              <span>{systemInfo.memoryUsage.used.toFixed(2)} / {systemInfo.memoryUsage.total.toFixed(2)} GB</span>
            </div>
            <Progress
              value={(systemInfo.memoryUsage.used / systemInfo.memoryUsage.total) * 100}
              className="h-2"
            />
          </div>
        </CardContent>
      </Card>
    </main>
  );
}
```

### Step 5: Create System Library

Create `src/lib/system.ts`:

```typescript
import os from "os";
import { exec } from "child_process";
import { promisify } from "util";

const execAsync = promisify(exec);

function getCpuUsage() {
  const cpus = os.cpus();
  return cpus.map((cpu) => {
    const total = Object.values(cpu.times).reduce((acc, tv) => acc + tv, 0);
    const usage = 100 - (100 * cpu.times.idle) / total;
    return usage.toFixed(1);
  });
}

async function getCpuTemp() {
  try {
    const { stdout } = await execAsync("vcgencmd measure_temp");
    // Temperature in Celsius
    return parseFloat(stdout.replace("temp=", "").replace("'C", ""));
  } catch (error) {
    console.error("Error reading CPU temperature:", error);
    return 0;
  }
}

function bytesToGB(bytes: number) {
  return bytes / (1024 * 1024 * 1024);
}

export async function getSystemDetails() {
  const cpuUsage = getCpuUsage();
  const totalMem = os.totalmem();
  const freeMem = os.freemem();
  const usedMem = totalMem - freeMem;
  const cpuTemp = await getCpuTemp();

  return {
    os,
    cpuTemp,
    cpuUsage,
    memoryUsage: {
      total: parseFloat(bytesToGB(totalMem).toFixed(2)),
      used: parseFloat(bytesToGB(usedMem).toFixed(2)),
      free: parseFloat(bytesToGB(freeMem).toFixed(2)),
    },
  };
}
```

### Step 6: Run Development Server

```bash
npm run dev
```

Visit `http://raspberrypi.local:3000/stats` from any device on your network.

---

## Internet Hosting with Cloudflare Tunnel

Host your Pi app securely over the internet without port forwarding or exposing your home IP.

### Prerequisites

- Cloudflare account with a domain
- Credit card on file (service is free, but required for verification)

### Step 1: Access Cloudflare Dashboard

1. Go to [Cloudflare Zero Trust Dashboard](https://one.dash.cloudflare.com/)
2. Navigate to **Access** → **Tunnels**

### Step 2: Create New Tunnel

1. Click **Create a tunnel**
2. Select tunnel type: **cloudflared**
3. Name your tunnel: `raspberrypi` (or any name you prefer)
4. Click **Save tunnel**

### Step 3: Install Connector on Pi

On the configuration page, select **Debian** as your OS and run the installation command on your Raspberry Pi:

```bash
# SSH into your Pi first
ssh pi@raspberrypi.local

# The command will look something like this:
curl -L --output cloudflared.deb https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-arm64.deb
sudo dpkg -i cloudflared.deb
sudo cloudflared service install <your-token-here>
```

Click **Next** after installation completes.

### Step 4: Route Traffic

Configure your public hostname:

**Public hostname:**
- Subdomain: `pi-stats` (optional)
- Domain: Select your domain from dropdown
- Path: Leave blank (or add `/stats` if needed)

**Service:**
- Type: `HTTP`
- URL: `localhost:3000`

Click **Save tunnel**

### Step 5: Access Your App

Your app is now available at:
- `https://pi-stats.yourdomain.com` (if you used subdomain)
- `https://yourdomain.com` (if no subdomain)

### Tunnel Management Commands

```bash
# Check tunnel status
sudo systemctl status cloudflared

# Restart tunnel
sudo systemctl restart cloudflared

# View logs
sudo journalctl -u cloudflared -f

# Stop tunnel
sudo systemctl stop cloudflared
```

### Security Considerations

1. **Enable Cloudflare Access** (optional): Add authentication to your tunnel
2. **Use HTTPS only**: Cloudflare automatically provides SSL
3. **Rate limiting**: Configure in Cloudflare dashboard
4. **Monitor logs**: Regularly check for suspicious activity

---

## Quick Reference Commands

```bash
# SSH into Pi
ssh pi@raspberrypi.local

# Copy files to Pi
scp -r ./myproject pi@raspberrypi.local:~/

# Check Pi IP address (run on Pi)
hostname -I

# Check running services (run on Pi)
sudo systemctl list-units --type=service --state=running

# Monitor system resources (run on Pi)
htop

# Test local Next.js app
curl http://localhost:3000/stats
```

---

## Troubleshooting

### VSCode Remote-SSH Issues
- Ensure SSH is enabled on Pi: `sudo systemctl enable ssh`
- Check firewall: `sudo ufw status`
- Verify connection: `ssh pi@raspberrypi.local` from terminal

### Next.js Build Issues
- Clear cache: `rm -rf .next && npm run dev`
- Check Node version: `node -v` (should be v20+)
- Verify permissions: `ls -la` in project directory

### Cloudflare Tunnel Not Working
- Check tunnel status: `sudo systemctl status cloudflared`
- Verify DNS: `nslookup yourdomain.com`
- Check port: `netstat -tuln | grep 3000`
- Review logs: `sudo journalctl -u cloudflared -n 50`

---

## Next Steps

- [ ] Set up VSCode Remote-SSH connection
- [ ] Choose between React+Flask or Next.js approach
- [ ] Configure Cloudflare Tunnel for internet access
- [ ] Add authentication to your stats dashboard
- [ ] Set up automatic startup on boot
- [ ] Configure SSL if hosting locally (not needed with Cloudflare)

---

**Last Updated:** 2025-11-06
