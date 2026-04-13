import json
from django.http import JsonResponse
from django.core.mail import send_mail
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt # Mematikan CSRF sementara agar Next.js bisa nembak ke sini
def send_contact_email(request):
    if request.method == 'POST':
        try:
            # 1. Tangkap JSON dari Next.js
            data = json.loads(request.body)
            
            # 2. Ekstrak data persis sesuai console.log Anda
            nama = data.get('nama')
            perusahaan = data.get('perusahaan')
            email_klien = data.get('email')
            telepon = data.get('telepon')
            linkedin = data.get('linkedin', '-')
            sumber = data.get('sumber')
            layanan = data.get('layanan')
            pesan = data.get('pesan')

            # 3. Rangkai isi email yang akan masuk ke inbox Anda
            subject = f"Pesan Baru Website PENTAS: {nama} - {perusahaan}"
            message = f"""
Halo Tim PENTAS,

Ada pesan baru dari formulir website:

=========================================
INFORMASI KLIEN
=========================================
Nama       : {nama}
Perusahaan : {perusahaan}
Email      : {email_klien}
Telepon    : {telepon}
LinkedIn   : {linkedin}

=========================================
DETAIL KEBUTUHAN
=========================================
Mengetahui PENTAS dari : {sumber}
Layanan yang diminati  : {layanan}

Pesan / Detail:
{pesan}
=========================================
            """

            # 4. Eksekusi pengiriman email
            send_mail(
                subject,
                message,
                'project@pentasconstruction.com', # Dikirim DARI sistem
                ['project@pentasconstruction.com'], # Dikirim KE inbox tim Anda
                fail_silently=False,
            )
            
            return JsonResponse({'status': 'success', 'message': 'Email berhasil terkirim!'})
            
        except Exception as e:
            print("Error kirim email:", str(e))
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
            
    return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)