"""Prerequisite check for the isolated vulnerable-VM practical."""
import shutil, subprocess
if __name__=='__main__':
    print('Target: instructor-approved isolated vulnerable VM (not included).')
    nmap=shutil.which('nmap'); print('nmap:',nmap or 'not installed')
    print('No target scan is launched by this helper. Configure a host-only VM first.')
