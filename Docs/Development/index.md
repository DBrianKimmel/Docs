# Development

This documents the development virtual machine that I have built and use.

## Creation

The server devel-01 is built as a debian 12 based server running on proxy-02.

## Settings

On the ProxMox Console do the following:
    Log in
    Application->SystemTools->Settings->Power
    Under PowerSavingOptions:
        ScreenBlank->Never
        AutomaticSuspend->Off

## Software packages added

* Ansible
* curl
* kicad
* wget
* Code (Visual Studio code IDE)

```bash
sudo apt install -y \
    ansible \
    ansible-lint \
    apache2-utils \
    curl \
    docker.io \
    kicad \
    wget
```

### Visual Studio IDE

```bash
sudo apt-get install wget gpg
wget -qO- https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > packages.microsoft.gpg
sudo install -D -o root -g root -m 644 packages.microsoft.gpg /etc/apt/keyrings/packages.microsoft.gpg
sudo sh -c 'echo "deb [arch=amd64,arm64,armhf signed-by=/etc/apt/keyrings/packages.microsoft.gpg] https://packages.microsoft.com/repos/code stable main" > /etc/apt/sources.list.d/vscode.list'
rm -f packages.microsoft.gpg

--or--
curl -fSsL https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor | sudo tee /usr/share/keyrings/vscode.gpg >/dev/null
echo deb [arch=amd64 signed-by=/usr/share/keyrings/vscode.gpg] https://packages.microsoft.com/repos/vscode stable main | sudo tee /etc/apt/sources.list.d/vscode.list
--then--

sudo apt install -y apt-transport-https
sudo apt update
sudo apt install -y code
```

## Sudo

Create a user briank.
Enable briank to sudo with no prompting.

```bash
echo "briank    ALL=(ALL:ALL) NOPASSWD: ALL" > /etc/sudoers.d/briank
```

## Automounts

```bash
sudo apt install -y nfs-common
sudo echo "10.87.1.91      nas-01" >> /etc/hosts
sudo mkdir /NAS
sudo cp NAS-Projects.mount /etc/systemd/system/NAS-Projects.mount
sudo cp NAS-Projects.automount /etc/systemd/system/NAS-Projects.automount
sudo systemctl daemon-reload
sudo systemctl start NAS-Projects.mount
sudo systemctl enable NAS-Projects.automount
```

## TailScale

```bash
curl -fsSL https://tailscale.com/install.sh | sh
```
