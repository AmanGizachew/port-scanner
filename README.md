# Port Scanner

Fast multi-threaded port scanner built with Python sockets.

## Features
- Multi-threaded scanning
- Interactive and CLI modes
- Saves scan results to `scan_results.txt`
- Maps open ports to known services

## Usage

### Interactive Mode
Run the script without arguments to use interactive mode:
```bash
python port_scanner.py
```

### CLI Mode
```bash
python port_scanner.py <target> [-s START] [-e END] [-t THREADS]
```

#### Arguments
- `target`: Target IP or Hostname
- `-s`, `--start`: Start port (default: 1)
- `-e`, `--end`: End port (default: 1024)
- `-t`, `--threads`: Number of threads (default: 150)
