# Remote use

Sunshine and Tailscale for the existing niri desktop on Arch Linux.
Run as the logged-in desktop user:

```sh
ansible-playbook main.yml --limit localhost --tags remote-use -K
```

Installs `sunshine-bin` through the shared AUR installer and installs Tailscale
and firewalld through pacman. Enables `tailscaled` and firewalld at boot and
Sunshine with the graphical session.

The `remote-use` firewall zone allows Sunshine streaming only on `tailscale0`.
UDP 41641 is allowed in the default zone to help Tailscale establish direct
connections. Legacy Sunshine port openings in that zone are removed. The
Sunshine web interface is not opened by this role; use it locally.

After the first run:

1. Run `sudo tailscale up` and follow the login link.
2. Open `https://localhost:47990` to create the Sunshine login.
3. Install Tailscale and Moonlight on Android. Sign into the same tailnet.
4. Add the address from `tailscale ip -4` in Moonlight and pair using Sunshine's PIN page.

Existing Sunshine settings, pairings, and Tailscale authentication are preserved.
Keep the laptop awake with niri running. This role does not change suspend,
screen locking, or router settings. Direct connectivity still depends on both networks.

If Ansible selects a broken mise Python shim, set
`ANSIBLE_PYTHON_INTERPRETER=/usr/bin/python3` when running the playbook.
