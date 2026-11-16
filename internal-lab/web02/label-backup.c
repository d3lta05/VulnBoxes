/*
 * label-backup: backs up LabelForge templates.
 * Installed SUID root so the service account can run it.
 *
 * INTENTIONALLY VULNERABLE: calls `tar` without an absolute path, so
 * whoever runs it controls which `tar` gets executed via $PATH.
 */
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main(void) {
    setgid(0);
    setuid(0);
    puts("[*] Backing up label templates to /tmp/labels-backup.tgz ...");
    int rc = system("tar -czf /tmp/labels-backup.tgz -C /opt/labelforge templates");
    puts(rc == 0 ? "[+] Done." : "[-] Backup failed.");
    return 0;
}
