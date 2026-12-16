module.exports = {
  apps: [
    {
      name: "file-watcher-bot",
      script: "./src/main.py",
      interpreter: "./.venv/bin/python",
      cwd: "~/Projects/file-watcher"
    }
  ]
};
