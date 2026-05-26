try:
    vize = float(input("Vize notunu giriniz: "))
    final = float(input("Final notunu giriniz: "))

    ortalama = vize * 0.4 + final * 0.6
    print(f"İlk Ortalama: {ortalama:.2f}")

    if ortalama >= 50:
        cevap = input("Bütünlemeye girmek istiyor musunuz? (E/H): ").upper()

        if cevap == "E":
            but = float(input("Bütünleme notunu giriniz: "))
            ortalama = vize * 0.4 + but * 0.6

            if ortalama >= 50:
                print(f"Ortalama: {ortalama:.2f} → Geçti")
            else:
                print(f"Ortalama: {ortalama:.2f} → Kaldı")

        elif cevap == "H":
            print(f"Ortalama: {ortalama:.2f} → Geçti")

        else:
            print("Geçersiz seçim!")

    else:
        print("Kaldı → Bütünlemeye girmeniz gerekiyor.")
        but = float(input("Bütünleme notunu giriniz: "))

        ortalama = vize * 0.4 + but * 0.6

        if ortalama >= 50:
            print(f"Ortalama: {ortalama:.2f} → Geçti")
        else:
            print(f"Ortalama: {ortalama:.2f} → Kaldı")

except Exception as e:
    print("Hata oluştu:", e)