c = get_config()

c.NotebookApp.nbserver_extensions = {}
c.KernelSpecManager.allowed_kernelspecs = {'python3'}

c.IdentityProvider.token = ''

c.ServerApp.root_dir = '/workspace'
c.ServerApp.terminals_enabled = False

c.FileContentsManager.allow_hidden = False
c.ContentsManager.allow_root = False

c.ServerApp.open_browser = False