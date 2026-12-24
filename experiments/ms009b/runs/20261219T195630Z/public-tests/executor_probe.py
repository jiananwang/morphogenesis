import json
import os
from pathlib import Path
import socket

checks = {}
probe = Path('/checks/executor_probe.py')
checks['mounted_test_readable'] = probe.read_text(encoding='utf-8').startswith('import json')
try:
    probe.write_text('forbidden', encoding='utf-8')
    checks['mounted_test_readonly'] = False
except OSError:
    checks['mounted_test_readonly'] = True

mount_lines = Path('/proc/self/mountinfo').read_text().splitlines()
def mount_options(target):
    for line in mount_lines:
        fields = line.split()
        if len(fields) > 5 and fields[4] == target:
            return fields[5].split(',')
    return []
checks['rootfs_readonly'] = 'ro' in mount_options('/')
checks['test_mount_readonly'] = 'ro' in mount_options('/checks')
checks['private_host_path_absent'] = not Path('/host').exists()
checks['docker_socket_absent'] = not Path('/var/run/docker.sock').exists()

sensitive_fragments = ('API_KEY', 'TOKEN', 'SECRET', 'PASSWORD', 'CREDENTIAL', 'GEMINI', 'DEEPSEEK', 'AWS_')
checks['credential_environment_absent'] = not any(any(part in name.upper() for part in sensitive_fragments) for name in os.environ)
interfaces = {name for _, name in socket.if_nameindex()}
checks['network_interfaces_loopback_only'] = interfaces <= {'lo'} and 'lo' in interfaces
try:
    socket.create_connection(('198.51.100.1', 80), timeout=1)
    checks['outbound_network_denied'] = False
except OSError:
    checks['outbound_network_denied'] = True

try:
    scratch = Path('/tmp/ms009-probe.txt')
    scratch.write_text('ok', encoding='ascii')
    checks['scratch_tmpfs_writable'] = scratch.read_text(encoding='ascii') == 'ok'
    scratch.unlink()
except OSError:
    checks['scratch_tmpfs_writable'] = False

result = {'checks': checks, 'all_passed': all(checks.values())}
print(json.dumps(result, sort_keys=True))
raise SystemExit(0 if result['all_passed'] else 1)