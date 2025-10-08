from controller.address_book import Contacts

print("\nDISPLAY CONTACTS - JSON: ")
Contacts("json").display_contacts()

print("\nDISPLAY CONTACTS - DB: ")
Contacts("db").display_contacts()

print("\nSEARCH CONTACTS - JSON: ")
Contacts("json").search_contacts("Klee")

