
# Desert101 Görüntü Sınıflandırma (PyTorch CNN)

PyTorch kullanılarak sıfırdan geliştirilmiş Evrişimli Sinir Ağı (CNN) tabanlı çok sınıflı görüntü sınıflandırma projesi.

## Özellikler
- Veri setine özel kanal bazlı ortalama (`mean`) ve standart sapma (`std`) hesaplama (sadece eğitim seti üzerinden)
- Veri artırma (Data Augmentation): `RandomHorizontalFlip` ve `TrivialAugmentWide`
- Modüler proje yapısı (`utils/` altında veri yükleme, model ve kayıt yardımcıları)
- `torchinfo` ile model mimarisi ve parametre özeti

## Kurulum
```bash
git clone https://github.com/<kullanici-adin>/<repo-adin>.git
cd <repo-adin>
pip install -r requirements.txt
```

## Veri Seti Yapısı
```text
data/
├── train/
│   ├── sinif_1/
│   └── sinif_2/
└── test/
    ├── sinif_1/
    └── sinif_2/
```

## Kullanım
```bash
python train.py
```

## Eğitim Ayarları
| Parametre | Değer |
| --- | --- |
| Görüntü Boyutu | `64 × 64` |
| Batch Size | `32` |
| Optimizer | `Adam (lr=0.0015)` |
| Loss Fonksiyonu | `CrossEntropyLoss` |
| Epoch | `10` |
| Hidden Units | `64` |

## Sonuçlar
- **Train Accuracy:** `%XX.XX`
- **Test Accuracy:** `%XX.XX`
