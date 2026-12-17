"""Reproduce local synthetic validation. Optional real data: FIREAI_DOWNLOAD_NYC=1 python run_all.py"""
import os,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def run(args): subprocess.run([sys.executable,*args],cwd=ROOT,check=True)
def main():
    print('== Generate test matrices ==');run(['-m','project_a.generate_cases'])
    print('== Automated tests ==');run(['-m','pytest','-q'])
    print('== Project A local calculation evaluation ==');run(['-m','project_a.evaluate'])
    print('== Project B synthetic injector evaluation ==');run(['-m','project_b.evaluate'])
    print('== Project B demo ==');run(['-m','project_b.demo'])
    if os.getenv('FIREAI_DOWNLOAD_NYC')=='1':
        print('== Download and profile actual NYC 311 2023 data ==')
        run(['-m','project_b.data_loader']);run(['-m','project_b.profile'])
    else:
        print('SKIPPED actual NYC data download. Set FIREAI_DOWNLOAD_NYC=1 with internet access to run it.')
    if os.getenv('GEMINI_API_KEY'):
        print('Gemini key detected. Live Gemini calls are opt-in per comparator; no billable calls made by default.')
    else: print('Gemini not configured; live LLM metrics remain pending.')
    print('Completed reproducible local run; see RESULTS_A.md and RESULTS_B.md for limitations.')
if __name__=='__main__': main()
