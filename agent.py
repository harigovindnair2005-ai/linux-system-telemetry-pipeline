import time
import psutil
from prometheus_client import start_http_server, Gauge, Info

# Existing Core Metrics
CPU_USAGE = Gauge('system_cpu_usage_percentage', 'Current utilization of the host CPU')
MEMORY_USAGE = Gauge('system_memory_usage_percentage', 'Current utilization of the host RAM')
NETWORK_DROPS_IN = Gauge('network_drops_in_total', 'Total incoming network packets dropped by the kernel')
NETWORK_DROPS_OUT = Gauge('network_drops_out_total', 'Total outgoing network packets dropped by the kernel')

# NEW: Prometheus Info metrics to track the top 3 heavy processes
TOP_PROCESS_1 = Info('top_process_cpu_rank1', 'Highest CPU consuming process details')
TOP_PROCESS_2 = Info('top_process_cpu_rank2', 'Second highest CPU consuming process details')
TOP_PROCESS_3 = Info('top_process_cpu_rank3', 'Third highest CPU consuming process details')

def gather_kernel_telemetry():
    """Queries the underlying Linux kernel abstractions to collect system states."""
    # Collect standard resource metrics
    CPU_USAGE.set(psutil.cpu_percent(interval=None))
    MEMORY_USAGE.set(psutil.virtual_memory().percent)
    
    net_counters = psutil.net_io_counters()
    NETWORK_DROPS_IN.set(net_counters.dropin)
    NETWORK_DROPS_OUT.set(net_counters.dropout)

    # NEW: Fetch all running processes, sort them by CPU consumption, and take the top 3
    try:
        processes = []
        for p in psutil.process_iter(attrs=['pid', 'name', 'cpu_percent']):
            # Filter out processes that haven't registered CPU cycles yet to avoid noise
            if p.info['cpu_percent'] is not None:
                processes.append(p.info)
        
        # Sort descending based on CPU utilization percentage
        top_consumers = sorted(processes, key=lambda x: x['cpu_percent'], reverse=True)[:3]
        
        # Map the top 3 processes to our Prometheus Info metrics safely
        if len(top_consumers) >= 1:
            TOP_PROCESS_1.info({'pid': str(top_consumers[0]['pid']), 'name': top_consumers[0]['name'], 'cpu': f"{top_consumers[0]['cpu_percent']}%"})
        if len(top_consumers) >= 2:
            TOP_PROCESS_2.info({'pid': str(top_consumers[1]['pid']), 'name': top_consumers[1]['name'], 'cpu': f"{top_consumers[1]['cpu_percent']}%"})
        if len(top_consumers) >= 3:
            TOP_PROCESS_3.info({'pid': str(top_consumers[2]['pid']), 'name': top_consumers[2]['name'], 'cpu': f"{top_consumers[2]['cpu_percent']}%"})
            
    except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
        # Handle cases where a process terminates midway during the audit loop
        pass

if __name__ == '__main__':
    metrics_port = 8000
    start_http_server(metrics_port)
    print(f"📡 Telemetry Agent updated and broadcasting on port {metrics_port}.")
    
    while True:
        gather_kernel_telemetry()
        time.sleep(2)