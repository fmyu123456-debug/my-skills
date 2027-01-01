package kr.malp.app;

import android.content.Context;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.security.MessageDigest;
import java.util.Iterator;
import org.json.JSONObject;

/** 첫 화면을 저장소에서 받아 둔다. 못 받으면 마지막으로 받은 화면, 그것도 없으면 앱에 든 화면을 쓴다. */
final class Live {
    private static final String ROOT = "https://raw.githubusercontent.com/fmyu123456-debug/my-skills/";
    private static final String API = "https://api.github.com/repos/fmyu123456-debug/my-skills/commits/";
    private static final String[] REFS = {"main", "claude/great-mendel-aujz6k"};
    private static final String DIR = "/malp-app/assets/", LIST = "live.json";
    private static final int MAX = 4 << 20;
    private final Context c;
    private final File root;
    private volatile int version;
    private volatile File dir; // null이면 앱에 든 화면

    Live(Context c) {
        this.c = c;
        root = new File(c.getFilesDir(), "live");
        try { version = new JSONObject(new String(read(c.getAssets().open(LIST)), "UTF-8")).getInt("v"); } catch (Exception e) { version = 0; }
        File[] all = root.listFiles();
        if (all != null) for (File f : all) if (f.getName().matches("v\\d{1,8}")) {
            int n = Integer.parseInt(f.getName().substring(1));
            if (n > version) { version = n; dir = f; }
        }
    }

    InputStream open(String name) throws IOException {
        File d = dir;
        return d == null ? c.getAssets().open(name) : new FileInputStream(new File(d, name));
    }

    /** 1 새 화면으로 바꿈, 0 이미 최신, -1 확인 못 함. 모든 파일이 맞을 때만 바꾼다. */
    synchronized int update(int app) {
        JSONObject best = null;
        String from = null;
        boolean seen = false;
        for (String ref : REFS) try {
            String base = ROOT + at(ref) + DIR;
            JSONObject j = new JSONObject(new String(get(base + LIST, null), "UTF-8"));
            seen = true;
            if (j.getInt("v") > (best == null ? version : best.getInt("v")) && j.optInt("app", 1) <= app) { best = j; from = base; }
        } catch (Exception e) { /* 다음 주소로 */ }
        if (best == null) return seen ? 0 : -1;
        File tmp = new File(root, "tmp");
        try {
            wipe(tmp);
            if (!tmp.mkdirs()) return -1;
            int v = best.getInt("v");
            JSONObject files = best.getJSONObject("files");
            if (!files.has("index.html")) return -1;
            for (Iterator<String> it = files.keys(); it.hasNext();) {
                String name = it.next(), want = files.getString(name);
                if (!name.matches("[a-z0-9_-]+\\.(html|webp|woff2)")) return -1;
                byte[] b = null;
                try { b = read(open(name)); } catch (IOException none) { /* 새 파일 */ }
                if (b == null || !want.equals(sha(b))) b = get(from + name, null);
                if (!want.equals(sha(b))) return -1;
                try (FileOutputStream o = new FileOutputStream(new File(tmp, name))) { o.write(b); o.getFD().sync(); }
            }
            File to = new File(root, "v" + v);
            wipe(to);
            if (!tmp.renameTo(to)) return -1;
            dir = to;
            version = v;
            return 1;
        } catch (Exception e) { return -1; } finally { wipe(tmp); }
    }

    /** 지금 쓰지 않는 예전 화면을 지운다. 화면을 다 연 뒤에 부른다. */
    void clean() {
        File[] all = root.listFiles();
        if (all != null) for (File f : all) if (f.getName().startsWith("v") && !f.equals(dir)) wipe(f);
    }

    /** 브랜치 주소는 5분까지 예전 것이 온다. 최신 커밋 번호를 알아내 그 주소로 받고, 못 알아내면 브랜치 이름을 쓴다. */
    private static String at(String ref) {
        try {
            String sha = new String(get(API + ref, "application/vnd.github.sha"), "UTF-8").trim();
            if (sha.matches("[0-9a-f]{40}")) return sha;
        } catch (IOException e) { /* 아래 */ }
        return ref;
    }

    private static byte[] get(String u, String accept) throws IOException {
        HttpURLConnection h = (HttpURLConnection) new URL(u).openConnection();
        h.setConnectTimeout(8000);
        h.setReadTimeout(15000);
        h.setUseCaches(false);
        if (accept != null) h.setRequestProperty("Accept", accept);
        try {
            if (h.getResponseCode() != 200) throw new IOException("http");
            return read(h.getInputStream());
        } finally { h.disconnect(); }
    }

    private static byte[] read(InputStream in) throws IOException {
        try (InputStream i = in) {
            ByteArrayOutputStream o = new ByteArrayOutputStream();
            byte[] b = new byte[16384];
            for (int n; (n = i.read(b)) > 0;) { o.write(b, 0, n); if (o.size() > MAX) throw new IOException("big"); }
            return o.toByteArray();
        }
    }

    private static String sha(byte[] b) throws Exception {
        StringBuilder s = new StringBuilder();
        for (byte x : MessageDigest.getInstance("SHA-256").digest(b)) s.append(String.format("%02x", x));
        return s.toString();
    }

    private static void wipe(File f) {
        File[] in = f.listFiles();
        if (in != null) for (File x : in) wipe(x);
        f.delete();
    }
}
