import mailbox
import email
from email.header import decode_header
from email.utils import parseaddr

def get_decoded_header(header_value):
    if not header_value:
        return ""
    decoded_list = decode_header(header_value)
    decoded_str = ""
    for content, encoding in decoded_list:
        if isinstance(content, bytes):
            if encoding:
                try:
                    decoded_str += content.decode(encoding)
                except LookupError:
                    decoded_str += content.decode('utf-8', errors='ignore')
                except UnicodeDecodeError:
                    decoded_str += content.decode('latin-1', errors='ignore')
            else:
                decoded_str += content.decode('utf-8', errors='ignore')
        else:
            decoded_str += str(content)
    return decoded_str

mbox_file = 'Gönderilenler.mbox'
output_file = 'mail.txt'

print(f"Processing {mbox_file}...")

try:
    mbox = mailbox.mbox(mbox_file)
    with open(output_file, 'w', encoding='utf-8') as f:
        count = 0
        for message in mbox:
            
            to_header = get_decoded_header(message['to'])
            
            # Extract just the email address part
            # parseaddr returns ('Real Name', 'email_address')
            name, email_address = parseaddr(to_header)
            
            if email_address:
                f.write(f"{email_address}\n")
                count += 1
            
            if count % 500 == 0:
                print(f"Extracted {count} emails...")

    print(f"Done! Extracted {count} recipient emails to {output_file}")

except FileNotFoundError:
    print(f"Error: {mbox_file} not found.")
except Exception as e:
    print(f"An error occurred: {e}")
