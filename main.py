import os
import sys
import subprocess

# On NixOS, pre-built dynamic wheels (like curl_cffi) need libstdc++.so.6.
# We automatically detect NixOS, find the library in the Nix store, and re-execute.
is_nixos = os.path.exists("/etc/nixos") or (os.path.exists("/etc/os-release") and "nixos" in open("/etc/os-release").read().lower())
if is_nixos and not os.environ.get("_NIXOS_LD_SET"):
    try:
        nix_path = subprocess.check_output(
            ["nix-build", "-E", "with import <nixpkgs> {}; stdenv.cc.cc.lib", "--no-out-link"],
            text=True, stderr=subprocess.DEVNULL, timeout=10
        ).strip()
        if nix_path:
            lib_path = f"{nix_path}/lib"
            env = os.environ.copy()
            current_ld = env.get("LD_LIBRARY_PATH", "")
            env["LD_LIBRARY_PATH"] = f"{lib_path}:{current_ld}" if current_ld else lib_path
            env["_NIXOS_LD_SET"] = "1"
            os.execve(sys.executable, [sys.executable] + sys.argv, env)
    except Exception:
        pass

import asyncio
import logging
from src import config
from src.client import DiscordWrapper
from src.listener import setup_events

def setup_logging():
    # Clear existing handlers to ensure our config takes precedence over discord.py
    for handler in logging.root.handlers[:]:
        logging.root.removeHandler(handler)

    logging.basicConfig(
        level=logging.INFO, 
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        stream=sys.stderr
    )

    # Silence verbose third-party loggers
    logging.getLogger("discord").setLevel(logging.WARNING)
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)

async def main():
    setup_logging()
    
    # Fix for 10-second delay in httpx (common in Linux environments)
    os.environ["HTTPX_IPV6"] = "0"
    
    logger = logging.getLogger('main')
    
    if not config.DISCORD_TOKEN or not config.CHANNEL_ID:
        logger.error("Missing DISCORD_TOKEN or DISCORD_CHANNEL_ID in config/env.")
        return

    # Initialize the client
    client = DiscordWrapper()
    
    # Attach the event listeners (on_ready, on_message)
    setup_events(client)
    
    # Start the bot (this runs forever until stopped)
    try:
        await client.start(config.DISCORD_TOKEN)
    except KeyboardInterrupt:
        logger.info("Bot stopped by user.")

if __name__ == '__main__':
    asyncio.run(main())
