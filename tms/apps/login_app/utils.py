import imaplib
import email
from email.header import decode_header
from django.core.mail import EmailMessage
from apps.core.models import Message, Employee

EMAIL_HOST = "imap.gmail.com"
EMAIL_USER = "mansour739240463@gmail.com"
EMAIL_PASSWORD = "escs pgyh ceff dlng"

def fetch_incoming_emails():
    mail = imaplib.IMAP4_SSL(EMAIL_HOST)
    mail.login(EMAIL_USER, EMAIL_PASSWORD)
    mail.select("inbox")

    status, messages = mail.search(None, 'UNSEEN')  # ✅ البحث عن الرسائل غير المقروءة فقط
    email_ids = messages[0].split()

    for email_id in email_ids:
        _, msg_data = mail.fetch(email_id, "(RFC822)")
        for response_part in msg_data:
            if isinstance(response_part, tuple):
                msg = email.message_from_bytes(response_part[1])

                subject, encoding = decode_header(msg["Subject"])[0]
                if isinstance(subject, bytes):
                    subject = subject.decode(encoding if encoding else "utf-8")

                from_email = msg.get("From")
                message_id = msg.get("Message-ID")
                in_reply_to = msg.get("In-Reply-To")

                # ✅ التأكد من أن المرسل مسجل في النظام
                sender = Employee.objects.filter(employee_email=from_email).first()
                if not sender:
                    print(f"الموظف {from_email} غير موجود في قاعدة البيانات.")
                    continue

                # ✅ استخراج محتوى الرسالة
                body = ""
                if msg.is_multipart():
                    for part in msg.walk():
                        content_type = part.get_content_type()
                        if content_type == "text/plain":
                            body = part.get_payload(decode=True).decode()
                            break
                else:
                    body = msg.get_payload(decode=True).decode()

                # ✅ البحث عن الرسالة الأصلية باستخدام `In-Reply-To`
                reply_to_message = None
                if in_reply_to:
                    clean_message_id = in_reply_to.strip('<>')  # إزالة "< >"
                    reply_to_message = Message.objects.filter(message_id=clean_message_id).first()

                # ✅ تحديد المستقبل بناءً على `reply_to`
                recipient = reply_to_message.sender if reply_to_message else None
                if not recipient:
                    print(f"تعذر تحديد المستقبل للرسالة: {subject}")
                    continue

                # ✅ حفظ الرسالة الجديدة في النظام
                new_message = Message.objects.create(
                    sender=sender,
                    recipient=recipient,
                    subject=subject,
                    body=body,
                    read=False,
                    reply_to=reply_to_message,
                    message_id=message_id
                )

                print(f"📥 تم استلام رسالة جديدة من {from_email}: {subject}")

    mail.logout()
