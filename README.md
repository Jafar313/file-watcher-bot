# File watcher

It is a simple python script that watch a directory for file changs and show these changes in `stdout`. The last target is to make this script a simple bot that upload the added files to private channel in `BALE`.

## How to run
The following command will run the project using pm2 and send the `/home/jafar/Downloads/` as watching `directory` argument to the process:

```bash
pm2 start ./Projects/file-watcher/main.py  --interpreter /home/jafar/Projects/file-watcher/.venv/bin/python -- /home/jafar/Downloads/
```