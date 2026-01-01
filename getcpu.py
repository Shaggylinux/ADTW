with open("/proc/cpuinfo", 'r') as f:
	for linea in f:
		if linea.startswith('model name'):
			print(linea.strip())
			break
