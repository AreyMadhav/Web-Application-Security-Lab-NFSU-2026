import re
sample="API_KEY='training-secret'\nsubprocess.check_output(f'ping {host}', shell=True)\n"
checks={'hard-coded secret':r'API_KEY\s*=','shell execution':r'shell\s*=\s*True','interpolated command':r'check_output\(f'}
if __name__=='__main__':
    for name,pattern in checks.items(): print(f'{name}: {bool(re.search(pattern,sample))}')
