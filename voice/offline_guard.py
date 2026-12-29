"""Local reference preflight. Linux blocks new and outgoing sockets with seccomp."""
import ctypes, ctypes.util, errno, platform, socket, wave
from pathlib import Path

def restrict_network(offline_confirmed=False):
    if platform.system()!='Linux':
        if not offline_confirmed:
            raise SystemExit('Disconnect all network interfaces or block this process outbound with your OS firewall first; then explicitly pass --offline-confirmed. This program cannot verify the firewall on this OS.')
        return 'user-confirmed offline; not kernel-verified'
    name=ctypes.util.find_library('seccomp')
    if not name:raise SystemExit('Reference mode requires libseccomp on Linux; cannot verify network isolation.')
    lib=ctypes.CDLL(name,use_errno=True)
    lib.seccomp_init.argtypes=[ctypes.c_uint32];lib.seccomp_init.restype=ctypes.c_void_p
    lib.seccomp_syscall_resolve_name.argtypes=[ctypes.c_char_p];lib.seccomp_syscall_resolve_name.restype=ctypes.c_int
    lib.seccomp_rule_add.argtypes=[ctypes.c_void_p,ctypes.c_uint32,ctypes.c_int,ctypes.c_uint];lib.seccomp_rule_add.restype=ctypes.c_int
    lib.seccomp_attr_set.argtypes=[ctypes.c_void_p,ctypes.c_uint,ctypes.c_uint32];lib.seccomp_attr_set.restype=ctypes.c_int
    lib.seccomp_load.argtypes=[ctypes.c_void_p];lib.seccomp_load.restype=ctypes.c_int
    lib.seccomp_release.argtypes=[ctypes.c_void_p]
    ctx=lib.seccomp_init(0x7fff0000) # default ALLOW
    if not ctx:raise SystemExit('Cannot initialize network guard')
    try:
        # TSYNC applies to all threads; child processes inherit the filter.
        if lib.seccomp_attr_set(ctx,4,1)!=0:raise SystemExit('Cannot set synchronized network guard')
        blocked=0x00050000|errno.EPERM
        for n in (b'socket',b'connect',b'sendto',b'sendmsg',b'sendmmsg',b'socketcall',b'io_uring_setup',b'io_uring_enter',b'io_uring_register'):
            nr=lib.seccomp_syscall_resolve_name(n)
            if nr>=0 and lib.seccomp_rule_add(ctx,blocked,nr,0)!=0:raise SystemExit('Cannot install network rule')
        if lib.seccomp_load(ctx)!=0:raise SystemExit('Cannot activate Linux network guard')
    finally:lib.seccomp_release(ctx)
    for family in (socket.AF_INET,socket.AF_INET6,socket.AF_UNIX):
        try:s=socket.socket(family,socket.SOCK_STREAM)
        except OSError as exc:
            if exc.errno!=errno.EPERM:raise SystemExit('Unexpected socket test failure; network guard unverified')
        else:s.close();raise SystemExit('Network guard test failed; refusing to process reference')
    return 'Linux seccomp socket guard verified'

def verify_reference(path):
    p=Path(path)
    if not p.is_file() or p.suffix.lower()!='.wav':raise SystemExit('Reference must be a local WAV file')
    try:
        with wave.open(str(p),'rb') as w:
            dur=w.getnframes()/w.getframerate()
            if w.getnchannels()!=1 or w.getsampwidth()!=2 or w.getcomptype()!='NONE' or not 3<=dur<=8:
                raise SystemExit('Use a 3–8 second mono, 16-bit PCM WAV reference')
    except (wave.Error,ZeroDivisionError,EOFError):raise SystemExit('Invalid PCM WAV reference')
