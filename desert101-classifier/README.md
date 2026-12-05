# Dessert101 CNN Image Classifier (PyTorch)

PyTorch kullanılarak sıfırdan geliştirilmiş Evrişimli Sinir Ağı (CNN) tabanlı çok sınıflı görüntü sınıflandırma projesi.

## Özellikler
- **Veri Setine Özel Normalizasyon:** Veri sızıntısını önlemek için yalnızca eğitim seti üzerinden RGB kanallarına ait ortalama (`mean`) ve standart sapma (`std`) değerleri hesaplanır.
- **Veri Artırma (Data Augmentation):** Eğitim sırasında `RandomHorizontalFlip` ve `TrivialAugmentWide` uygulanır.
- **Modüler Yapı:** Veri hazırlama, model mimarisi, dosya yolları ve model kaydetme işlemleri `utils/` altında ayrı modüller hâlinde düzenlenmiştir.
- **Model Özeti:** `torchinfo` ile katman boyutları ve parametre sayıları incelenir.

## Proje Yapısı
```text
dessert101-cnn-classifier/
├── data/                   # Veri seti (boyutu nedeniyle repo'ya dahil değildir)
│   ├── train/
│   └── test/
├── saved_model/            # Eğitilen model ağırlıkları
├── utils/
│   ├── paths.py
│   ├── helper.py
│   ├── CNN_model.py
│   └── save_model.py
├── train.py
├── requirements.txt
└── README.md
```

## Veri Seti
Veri seti dosya boyutu büyük olduğu için bu depoya dahil edilmemiştir.

- **Veri Seti Kaynağı:** [Veri Setini İndir](<VERI_SETI_LINKI>) *(Örn. Kaggle / Food-101 bağlantısı)*

İndirdikten sonra veri setini proje ana dizinindeki `data/` klasörüne aşağıdaki yapıda yerleştirin:
```text
data/
├── train/
│   ├── sinif_1/
│   ├── sinif_2/
│   └── ...
└── test/
    ├── sinif_1/
    ├── sinif_2/
    └── ...
```

## Kurulum
```bash
git clone https://github.com/<KULLANICI_ADIN>/<REPO_ADIN>.git
cd <REPO_ADIN>
pip install -r requirements.txt
```

## Kullanım
Veri setini `data/` klasörüne yerleştirdikten sonra eğitimi başlatın:
```bash
python train.py
```
Eğitim tamamlandığında model ağırlıkları `saved_model/` klasörüne kaydedilir.

## Eğitim Hiperparametreleri
| Parametre | Değer |
| --- | --- |
| Görüntü Boyutu | `64 × 64` |
| Batch Size | `32` |
| Optimizer | `Adam (lr = 0.0015)` |
| Kayıp Fonksiyonu | `CrossEntropyLoss` |
| Epoch Sayısı | `10` |
| Hidden Units | `64` |

## Sonuçlar

### Özet
| Metrik | Son Epoch (Epoch 10) | En İyi Test Sonucu (Epoch 8) |
| --- | --- | --- |
| **Train Loss** | `1.2743` | `1.2599` |
| **Train Accuracy** | `%42.68` | `%38.26` |
| **Test Loss** | `1.2671` | `1.2005` |
| **Test Accuracy** | `%45.67` | `%49.20` |

### Epoch Bazlı Eğitim Çıktısı
| Epoch | Train Loss | Train Acc | Test Loss | Test Acc |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 1.5238 | %24.15 | 1.4065 | %19.79 |
| 2 | 1.3968 | %22.99 | 1.3818 | %20.83 |
| 3 | 1.3791 | %30.40 | 1.3699 | %27.48 |
| 4 | 1.3715 | %32.68 | 1.3518 | %30.69 |
| 5 | 1.3400 | %38.62 | 1.3140 | %36.86 |
| 6 | 1.2762 | %43.66 | 1.3088 | %35.34 |
| 7 | 1.2670 | %41.79 | 1.2316 | %48.24 |
| 8 | 1.2599 | %38.26 | **1.2005** | **%49.20** |
| 9 | 1.2196 | %42.28 | 1.2782 | %38.46 |
| 10 | 1.2743 | %42.68 | 1.2671 | %45.67 |


## İletişim
- **LinkedIn:** [Ad Soyad](<LINKEDIN_LINKIN>)
- **GitHub:** [@<KULLANICI_ADIN>](https://github.com/<KULLANICI_ADIN>)
