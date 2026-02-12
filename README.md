# TFT on Linux

Guia e scripts para rodar **Teamfight Tactics (TFT)** nativamente no Linux usando [Waydroid](https://waydro.id/) (container Android).

Testado no **Bazzite (Fedora 43 / Kinoite)**.

## Como funciona

O Waydroid roda um container Android completo no Linux. Com a tradução ARM (libndk/libhoudini) e Google Play Services instalados, o TFT da Play Store funciona normalmente.

## Requisitos

- Linux com Wayland (Bazzite, Fedora, etc.)
- [Waydroid](https://docs.waydro.id/usage/install-on-desktops) instalado e configurado
- Python 3 com `evdev` (para o script de controle, opcional)

## Passo a passo

### 1. Instalar o Waydroid

Siga a [documentacao oficial do Waydroid](https://docs.waydro.id/usage/install-on-desktops) para sua distro.

```bash
# Inicializar o Waydroid
sudo waydroid init
```

### 2. Instalar Google Apps e traducao ARM

Use o [waydroid_script](https://github.com/casualsnek/waydroid_script) para instalar os componentes necessarios:

```bash
git clone https://github.com/casualsnek/waydroid_script
cd waydroid_script
python3 -m venv venv
venv/bin/pip install -r requirements.txt

# Instalar Google Apps (necessario para a Play Store)
sudo venv/bin/python3 main.py install gapps

# Instalar traducao ARM (necessario para rodar apps ARM no x86)
# Use libndk para AMD ou libhoudini para Intel
sudo venv/bin/python3 main.py install libndk

# Registrar dispositivo no Google (necessario para Play Store funcionar)
sudo venv/bin/python3 main.py certified
```

Apos o comando `certified`, copie o ID numerico e registre em: https://google.com/android/uncertified/

Aguarde 10-20 minutos, limpe o cache do Google Play Services e faca login.

### 3. Instalar o TFT

1. Abra o Waydroid: `waydroid show-full-ui`
2. Faca login na Play Store
3. Busque e instale o **Teamfight Tactics**

### 4. Jogar

Abra o TFT pelo Waydroid e jogue normalmente com mouse e teclado.

## Scripts extras (opcional)

### Controle via gamepad (`tft_pro.py`)

Script que mapeia um controle (DualShock 4 / Wireless Controller) para controlar o mouse dentro do Waydroid.

```bash
pip install evdev
sudo python3 tft_pro.py
```

### Monitor automatico (`tft_monitor.sh`)

Detecta quando o TFT esta aberto e ativa automaticamente o script do controle.

```bash
chmod +x tft_monitor.sh
./tft_monitor.sh
```

## Problemas comuns

- **Play Store nao funciona**: Verifique se registrou o dispositivo com `certified` e aguardou o tempo necessario
- **App crasha ao abrir**: Certifique-se de que `libndk` ou `libhoudini` esta instalado
- **Performance ruim**: Tente usar `libhoudini` ao inves de `libndk` (ou vice-versa) dependendo do seu processador (Intel/AMD)

## Creditos

- [Waydroid](https://github.com/waydroid/waydroid)
- [waydroid_script](https://github.com/casualsnek/waydroid_script) por casualsnek
