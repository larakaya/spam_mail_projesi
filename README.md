Metin Analizi Tabanlı Spam Filtreleme Sistemi


Proje Amacı
Bu proje, sisteme girilen e-posta veya mesaj metinlerini analiz ederek istenmeyen (spam) içerikleri tespit etmek amacıyla geliştirilmiş bir veri işleme ve sınıflandırma yazılımıdır.

Kullanılan Teknolojiler
Dil: Python

Veri Analitiği & Sınıflandırma: Scikit-learn

Doğal Dil İşleme (NLP): NLTK

Kullanıcı Arayüzü: Streamlit

Veri Seti
Projenin temel metin analizi ve kalıp çıkarma süreçlerinde, literatürde yaygın olarak kullanılan SMS Spam Collection veri setinden yararlanılmıştır.

Algoritma ve Metotlar
Metinsel verileri sayısal matrislere dönüştürmek amacıyla TF-IDF (Term Frequency-Inverse Document Frequency) vektörleştirme yöntemi kullanılmıştır. Sınıflandırma ve doğrulama işlemleri ise Lojistik Regresyon (Logistic Regression) algoritması mimarisi üzerine kurulmuştur.

Çalışma Mantığı
Ön İşleme: Kullanıcı arayüzünden alınan metin öncelikle noktalama işaretlerinden, gereksiz eklerden ve duraklama kelimelerinden (stop words) arındırılır.
Vektörleştirme: Temizlenen metin, TF-IDF matrisine dönüştürülerek frekans analizine tabi tutulur.
Sınıflandırma: Eğitilmiş lojistik regresyon fonksiyonu, metnin ağırlık skorlarını hesaplayarak "Spam" veya "Güvenli" olarak kategorize eder.

Entegrasyon ve Hibrit Filtreleme
Kaynak veri seti İngilizce odaklı olduğundan, Türkçe metinlerdeki başarı oranını artırmak amacıyla sisteme kural tabanlı bir Türkçe filtreleme modülü entegre edilmiştir. Bu sayede sistem, hibrit bir yapıda çalışarak yerel dildeki istenmeyen anahtar kelimeleri de yakalayabilmektedir.

Sonuç:
Geliştirilen filtreleme motoru, yüksek doğruluk oranıyla istenmeyen mesajları tespit ederek kullanıcı arayüzü üzerinden raporlayabilmektedir.