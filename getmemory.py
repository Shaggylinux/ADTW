with open("/proc/meminfo", 'rw') as f:
	for linea in f:
		if linea.startswith('MemTotal'):
			print(linea.strip())
			break
