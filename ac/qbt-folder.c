#define _GNU_SOURCE
#include <dirent.h>
#include <fcntl.h>
#include <mntent.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

/* Arguments are operation, managed mount point and a hex-encoded relative path. */
static int nibble(char c)
{
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    return -1;
}

static int decode(const char *hex, char *out, size_t cap)
{
    size_t i, n = strlen(hex);
    if ((n % 2) || n / 2 >= cap) return -1;
    for (i = 0; i < n; i += 2) {
        int a = nibble(hex[i]), b = nibble(hex[i + 1]);
        if (a < 0 || b < 0) return -1;
        int c = a * 16 + b;
        if (c < 32 || c == 127) return -1;
        *out++ = (char)c;
    }
    *out = 0;
    return 0;
}

static int writable_mount(const char *path, int fd)
{
    FILE *f = setmntent("/proc/mounts", "r");
    struct mntent *m;
    struct stat pinned, live;
    int ok = 0;
    if (!f) return 0;
    while ((m = getmntent(f)))
        if (!strcmp(m->mnt_dir, path) && !strncmp(m->mnt_fsname, "/dev/sd", 7) &&
            hasmntopt(m, "rw") && !fstat(fd, &pinned) && !stat(path, &live) &&
            pinned.st_dev == live.st_dev && pinned.st_ino == live.st_ino) ok = 1;
    endmntent(f);
    return ok;
}

static int folders(int fd, dev_t device)
{
    DIR *dir = fdopendir(fd);
    struct dirent *e;
    struct stat st;
    if (!dir) return 1;
    puts("OK");
    while ((e = readdir(dir))) {
        const unsigned char *p = (const unsigned char *)e->d_name;
        if (!strcmp(e->d_name, ".") || !strcmp(e->d_name, "..")) continue;
        if (fstatat(fd, e->d_name, &st, AT_SYMLINK_NOFOLLOW) ||
            !S_ISDIR(st.st_mode) || st.st_dev != device) continue;
        while (*p && *p >= 32 && *p != 127) p++;
        if (*p) continue;
        for (p = (const unsigned char *)e->d_name; *p; ++p) printf("%02x", *p);
        putchar('\n');
    }
    closedir(dir);
    return 0;
}

int main(int argc, char **argv)
{
    char path[301], walk[sizeof(path)], *cur, *part;
    struct stat st;
    const int flags = O_DIRECTORY | O_NOFOLLOW | O_RDONLY;
    if (argc != 4 || strncmp(argv[2], "/media/", 7) || !argv[2][7] || strchr(argv[2]+7, '/')) return 1;
    if (decode(argv[3], path, sizeof(path)) < 0) return 1;
    int fd = open(argv[2], flags);
    if (fd < 0 || !writable_mount(argv[2], fd) || fstat(fd, &st)) return 1;
    dev_t device = st.st_dev;
    strcpy(walk, path);
    cur = walk;
    while (*path && (part = strsep(&cur, "/"))) {
        if (!*part || !strcmp(part, ".") || !strcmp(part, "..")) return 1;
        if (!cur && !strcmp(argv[1], "mkdir") && mkdirat(fd, part, 0755)) return 1;
        int next = openat(fd, part, flags);
        if (next < 0 || fstat(next, &st) || st.st_dev != device) return 1;
        close(fd);
        fd = next;
    }
    if (!strcmp(argv[1], "list")) return folders(fd, device);
    if (!strcmp(argv[1], "path")) {
        printf("%s%s%s\n", argv[2], *path ? "/" : "", path);
        return 0;
    }
    return strcmp(argv[1], "mkdir") || !*path;
}
