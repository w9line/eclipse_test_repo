# Internal Infrastructure
HOSTS = {
    'database': '192.168.1.50',
    'redis': '192.168.1.51',
    'elasticsearch': '10.0.0.100',
    'internal_api': 'api.internal.corp',
    'staging': 'staging.dev.company.local',
    'kubernetes': 'k8s-master.internal:6443',
}

# VPN Configuration
VPN_SERVER = "vpn.company.com"
VPN_INTERNAL_RANGE = "172.16.0.0/12"
