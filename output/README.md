# Output Folder

Folder ini berisi **semua hasil analisis dalam format Excel** yang siap digunakan oleh Power BI untuk membangun dashboard interaktif.

## 📊 File yang Akan Dihasilkan

### 1. **rfm_segmentation.xlsx**
**Deskripsi:** Hasil analisis RFM (Recency, Frequency, Monetary) untuk segmentasi pelanggan.

**Kolom:**
- `CustomerID` - ID pelanggan unik
- `Country` - Negara pelanggan
- `Recency` - Hari sejak pembelian terakhir
- `Frequency` - Jumlah transaksi
- `Monetary` - Total nilai pembelian
- `R_Score` - Skor Recency (1-5)
- `F_Score` - Skor Frequency (1-5)
- `M_Score` - Skor Monetary (1-5)
- `RFM_Score` - Gabungan skor (555 = Champions)
- `Segment` - Label segmen (Champions, Loyal, At Risk, Lost, dll)

**Use Case:** Targeting kampanye marketing berdasarkan segmen pelanggan

---

### 2. **market_basket_rules.xlsx**
**Deskripsi:** Hasil Market Basket Analysis menggunakan algoritma Apriori untuk menemukan asosiasi produk.

**Kolom:**
- `Antecedents` - Produk A (dibeli pertama)
- `Consequents` - Produk B (sering dibeli bersamaan)
- `Support` - Seberapa sering kombinasi muncul
- `Confidence` - Probabilitas membeli B jika membeli A
- `Lift` - Kekuatan asosiasi (>1 = positif)
- `Antecedent_Count` - Jumlah transaksi produk A
- `Consequent_Count` - Jumlah transaksi produk B

**Use Case:** Rekomendasi bundling produk, cross-selling strategy

---

### 3. **sarima_forecast.xlsx**
**Deskripsi:** Hasil prediksi demand menggunakan model SARIMA (Seasonal ARIMA).

**Kolom:**
- `Date` - Tanggal (weekly/monthly)
- `Actual_Sales` - Penjualan aktual (historical)
- `Predicted_Sales` - Prediksi penjualan
- `Lower_Bound` - Batas bawah confidence interval
- `Upper_Bound` - Batas atas confidence interval
- `RMSE` - Root Mean Squared Error
- `MAE` - Mean Absolute Error

**Use Case:** Perencanaan inventaris, demand forecasting

---

### 4. **monthly_sales_trend.xlsx**
**Deskripsi:** Agregasi penjualan per bulan untuk analisis tren musiman.

**Kolom:**
- `Year` - Tahun
- `Month` - Bulan (1-12)
- `Month_Name` - Nama bulan (January, February, ...)
- `Total_Revenue` - Total pendapatan
- `Total_Transactions` - Jumlah transaksi
- `Total_Quantity` - Total barang terjual
- `Avg_Order_Value` - Rata-rata nilai order
- `Unique_Customers` - Jumlah pelanggan unik

**Use Case:** Identifikasi peak season, perencanaan promosi

---

### 5. **daily_sales_pattern.xlsx**
**Deskripsi:** Pola penjualan berdasarkan hari dalam seminggu.

**Kolom:**
- `DayOfWeek` - Hari (0=Monday, 6=Sunday)
- `Day_Name` - Nama hari (Monday, Tuesday, ...)
- `Total_Revenue` - Total pendapatan
- `Total_Transactions` - Jumlah transaksi
- `Avg_Revenue` - Rata-rata pendapatan per hari
- `Avg_Transactions` - Rata-rata transaksi per hari

**Use Case:** Staffing optimization, promotional timing

---

### 6. **top_products.xlsx**
**Deskripsi:** Produk dengan performa terbaik berdasarkan revenue dan quantity.

**Kolom:**
- `StockCode` - Kode produk
- `Description` - Deskripsi produk
- `Total_Quantity` - Total unit terjual
- `Total_Revenue` - Total pendapatan
- `Avg_Price` - Harga rata-rata
- `Transaction_Count` - Jumlah transaksi
- `Revenue_Rank` - Ranking berdasarkan revenue
- `Quantity_Rank` - Ranking berdasarkan quantity

**Use Case:** Product portfolio management, inventory prioritization

---

### 7. **geographic_sales.xlsx**
**Deskripsi:** Analisis penjualan berdasarkan negara/wilayah geografis.

**Kolom:**
- `Country` - Nama negara
- `Total_Revenue` - Total pendapatan
- `Total_Customers` - Jumlah pelanggan unik
- `Total_Transactions` - Jumlah transaksi
- `Total_Quantity` - Total barang terjual
- `Avg_Order_Value` - Rata-rata nilai order
- `Revenue_Percentage` - % kontribusi terhadap total revenue
- `Revenue_Rank` - Ranking negara

**Use Case:** Market expansion strategy, regional targeting

---

## 🔄 Cara Regenerate Files

Jika file hilang atau perlu diupdate, jalankan:

```bash
# Run semua notebooks secara berurutan
cd notebooks
jupyter notebook 01_EDA.ipynb           # Generate files 4-7
jupyter notebook 02_RFM_Analysis.ipynb  # Generate file 1
jupyter notebook 03_Market_Basket.ipynb # Generate file 2
jupyter notebook 04_SARIMA_Forecasting.ipynb # Generate file 3

# Atau jalankan scripts langsung
cd ../scripts
python rfm_analysis.py
python market_basket.py
python sarima_model.py
```

---

## 📈 Integration dengan Power BI

1. Buka Power BI Desktop
2. **Get Data → Excel Workbook**
3. Navigate ke folder `output/`
4. Select semua `.xlsx` files
5. Load data
6. Setup relationships di **Model View**
7. Build visualizations di **Report View**

---

**Note:** File-file ini akan di-generate oleh Python scripts dan Jupyter notebooks. Jangan edit manual untuk menjaga data integrity.
