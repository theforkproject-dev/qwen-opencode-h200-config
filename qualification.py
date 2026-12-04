"""Internal, content-free runtime evidence. No arbitrary reads or administration."""
import hashlib,http.client,importlib.metadata,json,os,pathlib,re,subprocess,time
from http.server import BaseHTTPRequestHandler,HTTPServer
M=pathlib.Path('/tinfoil/models/qwen4')
SAFE_FILES=['config.json','generation_config.json','tokenizer_config.json','tokenization_qwen4.py','encoding_qwen4.py','processing_qwen4.py','model.safetensors.index.json','tiktoken.model']
PINNED={'model':'Qwen/Qwen4-35B-A3B','revision':'849378c8db0d4537b7c6731738147378729d8920','weights':'BF16','kv_cache':'NVFP4','indexer_cache':'FP8','active_model_path':str(M),'adapter_loaded':False}
RECEIPT={'identity':PINNED,'files':{},'packages':{},'started_at':time.time()}
for f in SAFE_FILES:
 p=M/f
 if p.is_file():RECEIPT['files'][f]=hashlib.sha256(p.read_bytes()).hexdigest()
for n in ['vllm','torch','transformers','tokenizers','safetensors','tiktoken']:
 try:RECEIPT['packages'][n]=importlib.metadata.version(n)
 except importlib.metadata.PackageNotFoundError:RECEIPT['packages'][n]=None
PREFIXES=('vllm:num_requests_running','vllm:num_requests_waiting','vllm:kv_cache_usage_perc','vllm:gpu_cache_usage_perc','vllm:prefix_cache_queries','vllm:prefix_cache_hits','vllm:prompt_tokens','vllm:generation_tokens','vllm:request_success','vllm:time_to_first_token_seconds','vllm:time_per_output_token_seconds','vllm:e2e_request_latency_seconds','vllm:spec_decode','vllm:request_queue_time_seconds','vllm:request_prefill_time_seconds','vllm:request_decode_time_seconds')
class H(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  if self.path!='/receipt':self.send_error(404);return
  out={**RECEIPT,'observed_at':time.time()}
  try:
   r=subprocess.run(['nvidia-smi','--query-gpu=name,uuid,driver_version,memory.total,memory.used,memory.free,utilization.gpu,utilization.memory,power.draw,clocks.sm','--format=csv,noheader,nounits'],capture_output=True,text=True,timeout=4)
   out['nvidia_smi']={'exit':r.returncode,'csv':r.stdout.strip()[:2000],'memory_units':'MiB, sampled allocation; not exhaustive peak'}
  except Exception:out['nvidia_smi']={'error':'unavailable'}
  out['cgroup']={}
  for n in ['memory.current','memory.peak','memory.max','memory.events']:
   p=pathlib.Path('/sys/fs/cgroup')/n
   if p.exists():out['cgroup'][n]=p.read_text()[:1000]
  c=http.client.HTTPConnection('127.0.0.1',8000,timeout=3)
  try:
   c.request('GET','/metrics');r=c.getresponse();text=r.read(2*1024*1024).decode();out['metrics_status']=r.status
   # Strict static metric names, numeric values and no labels in output.
   ms={}
   for line in text.splitlines():
    if not line.startswith(PREFIXES):continue
    m=re.fullmatch(r'([a-zA-Z_:][a-zA-Z0-9_:]*)(?:\{[^\n]*\})?\s+([-+0-9.eE]+)',line)
    if m:ms.setdefault(m[1],[]).append(float(m[2]))
   out['metrics']=ms
  except Exception:out['metrics_status']='unavailable'
  finally:c.close()
  b=json.dumps(out).encode();self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(b)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(b)
HTTPServer(('0.0.0.0',8002),H).serve_forever()
