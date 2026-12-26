"""Windows'ta Linux Log Analizi için bir kez çalıştırılacak kısayol yardımcısı."""

import os
import subprocess
import sys
from pathlib import Path
from tkinter import Tk, filedialog, messagebox


##### WINDOWS MASAÜSTÜ KISAYOLU #####
# Dosya yolları komut metnine eklenmez. Boşluk ve Türkçe karakterler korunur.
KISAYOL_KOMUTU = r"""
$ErrorActionPreference = 'Stop'
$masaustu = [Environment]::GetFolderPath('DesktopDirectory')
if (-not $masaustu) { throw 'Desktop not found.' }
$yol = Join-Path $masaustu 'Linux Log Analizi.lnk'
$kabuk = New-Object -ComObject WScript.Shell
$kisayol = $kabuk.CreateShortcut($yol)
$hedef = '{0}{1}{0}' -f [char]34, $env:LLA_ARAYUZ
if ((Test-Path -LiteralPath $yol) -and ($kisayol.Arguments -ne $hedef)) {
    exit 12
}
$kisayol.TargetPath = $env:LLA_PYTHONW
$kisayol.Arguments = $hedef
$kisayol.WorkingDirectory = $env:LLA_KLASOR
$kisayol.Description = 'Linux Log Analizi'
if ($env:LLA_SIMGE) { $kisayol.IconLocation = $env:LLA_SIMGE + ',0' }
$kisayol.Save()
if (-not (Test-Path -LiteralPath $yol -PathType Leaf)) { exit 13 }
"""


def simge_hazirla(klasor):
    """Projedeki kalkanı kullan; simge oluşturulamazsa kısayol yine çalışır."""
    if (klasor / "kalkan.ico").is_file():
        return str(klasor / "kalkan.ico")
    try:
        from PIL import Image
        simge = Path(os.environ["LOCALAPPDATA"]) / "LinuxLogAnalizi" / "kalkan.ico"
        simge.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(klasor / "kalkan.png") as kaynak:
            resim = kaynak.convert("RGBA")
            resim.thumbnail((256, 256), Image.Resampling.LANCZOS)
            kare = Image.new("RGBA", (256, 256))
            kare.paste(resim, ((256 - resim.width) // 2, (256 - resim.height) // 2))
            kare.save(simge, format="ICO", sizes=[(n, n) for n in (16, 32, 48, 64, 128, 256)])
        return str(simge)
    except (ImportError, KeyError, OSError, ValueError, AttributeError):
        return ""


def kisayol_olustur(arayuz):
    klasor = arayuz.parent
    for ad in ("arayuz.py", "log_okuyucu.py", "kalkan.png"):
        if not (klasor / ad).is_file():
            raise FileNotFoundError(f"{ad} bulunamadı. Bitirme projesinin klasörünü seç.")

    # VS Code'da bu dosya için seçilen Python'un konsolsuz sürümü.
    pythonw = Path(sys.executable).with_name("pythonw.exe")
    if not pythonw.is_file():
        raise FileNotFoundError("pythonw.exe bulunamadı. VS Code'da projeyi çalıştıran Python'u seç.")
    try:
        import customtkinter
        from PIL import Image
    except ImportError as hata:
        raise RuntimeError("VS Code'da arayuz.py dosyasını çalıştırdığın Python'u seçip tekrar dene.") from hata

    sonuc = subprocess.run(
        ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", KISAYOL_KOMUTU],
        env=dict(os.environ, LLA_ARAYUZ=str(arayuz), LLA_PYTHONW=str(pythonw),
                 LLA_KLASOR=str(klasor), LLA_SIMGE=simge_hazirla(klasor)),
        creationflags=subprocess.CREATE_NO_WINDOW, capture_output=True, timeout=30
    )
    if sonuc.returncode == 12:
        raise RuntimeError("Masaüstünde aynı isimde başka bir kısayol var. Önce onun adını değiştir.")
    if sonuc.returncode:
        raise RuntimeError(f"Windows kısayolu kaydedemedi. Hata kodu: {sonuc.returncode}")


def baslat():
    if sys.platform != "win32":
        sys.exit("Bu yardımcı Windows masaüstü içindir.")
    pencere = Tk()
    pencere.withdraw()
    try:
        arayuz = Path(__file__).resolve().with_name("arayuz.py")
        if not arayuz.is_file():
            secim = filedialog.askopenfilename(
                title="Bitirme projesindeki arayuz.py dosyasını seç",
                filetypes=[("Proje arayüzü", "arayuz.py")], parent=pencere
            )
            if not secim:
                return
            arayuz = Path(secim).resolve()
        if arayuz.name.lower() != "arayuz.py":
            raise ValueError("Lütfen projenin arayuz.py dosyasını seç.")
        kisayol_olustur(arayuz)
        messagebox.showinfo("Kısayol hazır", "Masaüstündeki Linux Log Analizi kısayoluna "
                            "çift tıklayarak projeyi açabilirsin.", parent=pencere)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as hata:
        messagebox.showerror("Kısayol oluşturulamadı", str(hata), parent=pencere)
    finally:
        pencere.destroy()


if __name__ == "__main__":
    baslat()
