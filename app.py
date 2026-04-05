from flask import Flask, render_template, request

app = Flask(__name__)

# Variabel nama sesuai permintaan Anda
variabel_nama = 'Ahmad Fikrul'

@app.route('/', methods=['GET', 'POST'])
def hello_semua():
    hasil = None
    gaji = 0
    
    if request.method == 'POST':
        # Mengambil input gaji dari form HTML (name="gaji")
        try:
            gaji_input = request.form.get('gaji', 0)
            gaji = float(gaji_input) if gaji_input else 0
            
            # Logika pembagian manajemen keuangan
            hasil = {
                "kebutuhan": gaji * 0.40,
                "keinginan": gaji * 0.10,
                "investasi": gaji * 0.20,
                "dana_darurat": gaji * 0.15,
                "dana_tua": gaji * 0.15
            }
        except ValueError:
            hasil = None

    # Mengirimkan variabel ke index.html
    return render_template('index.html', nama=variabel_nama, hasil=hasil, gaji=gaji)

# Bagian ini CRITICAL: Pastikan baris di bawah ini menjorok ke dalam (indentasi)
if __name__ == '__main__':
    app.run(debug=True)