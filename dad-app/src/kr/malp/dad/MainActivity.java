package kr.malp.dad;

import android.Manifest;
import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.graphics.Insets;
import android.net.Uri;
import android.os.Bundle;
import android.graphics.Typeface;
import android.view.Gravity;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.webkit.GeolocationPermissions;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.LinearLayout;
import android.widget.TextView;
import android.widget.Toast;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.List;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import org.json.JSONObject;

/**
 * 화면은 모두 앱 안에 있다. 첫 화면은 index.html, 유가네 체험단은 y/index.html.
 * 전화와 문자는 폰의 앱을 열어 줄 뿐 직접 걸거나 보내지 않는다. 바깥 사이트는 폰의 브라우저나 유튜브로 연다.
 */
public class MainActivity extends Activity {
    private static final String HOME = "file:///android_asset/index.html";
    private static final String IN = "in.dad.malp.invalid"; // 앱 안 파일만 주는 이름. 인터넷에는 없는 주소
    private static final List<String> FEEDS = Arrays.asList("www.yna.co.kr", "news.sbs.co.kr", "trends.google.com", "www.youtube.com");
    private final ExecutorService pool = Executors.newFixedThreadPool(4);
    private WebView web;
    private TextView home; // 유가네 화면에서만 맨 위에 보이는 돌아가기 줄
    private int top, bottom, ime;
    private boolean ready;
    private ValueCallback<Uri[]> pick;
    private GeolocationPermissions.Callback geo;
    private String geoFrom;

    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().setDecorFitsSystemWindows(false);
        web = new WebView(this);
        web.getSettings().setJavaScriptEnabled(true);
        web.getSettings().setDomStorageEnabled(true);
        web.getSettings().setTextZoom(100);
        web.setBackgroundColor(0xFF1A120D);
        web.setOverScrollMode(WebView.OVER_SCROLL_NEVER);
        web.addJavascriptInterface(new Object() {
            @JavascriptInterface public void open(String u) { runOnUiThread(() -> go(Uri.parse(u))); }
            @JavascriptInterface public void page(String p) { runOnUiThread(() -> web.loadUrl("y".equals(p) ? "https://" + IN + "/y/index.html" : HOME)); }
            @JavascriptInterface public void load(String k, String u) { pool.execute(() -> feed(k, u)); }
        }, "App");
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { go(r.getUrl()); return true; }
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) { return IN.equals(r.getUrl().getHost()) ? asset(r.getUrl().getPath()) : null; }
            @Override public void onPageFinished(WebView v, String url) { ready = true; insets(); }
            @Override public void onPageStarted(WebView v, String url, android.graphics.Bitmap i) { ready = false; insets(); }
        });
        web.setWebChromeClient(new WebChromeClient() {
            @Override public void onGeolocationPermissionsShowPrompt(String from, GeolocationPermissions.Callback cb) {
                if (checkSelfPermission(Manifest.permission.ACCESS_COARSE_LOCATION) == PackageManager.PERMISSION_GRANTED) { cb.invoke(from, true, false); return; }
                geo = cb; geoFrom = from;
                requestPermissions(new String[]{Manifest.permission.ACCESS_COARSE_LOCATION, Manifest.permission.ACCESS_FINE_LOCATION}, 1);
            }
            @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) {
                if (pick != null) pick.onReceiveValue(null);
                pick = cb;
                try { startActivityForResult(p.createIntent().putExtra(Intent.EXTRA_ALLOW_MULTIPLE, true), 2); return true; }
                catch (ActivityNotFoundException e) { pick = null; return false; }
            }
        });
        home = new TextView(this);
        home.setText("←  아빠 앱으로");
        home.setTextSize(21); home.setTypeface(Typeface.DEFAULT_BOLD); home.setTextColor(0xFFFFFFFF); home.setBackgroundColor(0xFFC4161C);
        home.setGravity(Gravity.CENTER_VERTICAL); home.setVisibility(View.GONE);
        home.setOnClickListener(v -> web.loadUrl(HOME));
        LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL); box.setBackgroundColor(0xFF1A120D);
        box.addView(home, new LinearLayout.LayoutParams(-1, -2));
        box.addView(web, new LinearLayout.LayoutParams(-1, 0, 1));
        box.setOnApplyWindowInsetsListener((v, in) -> {
            Insets b = in.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout());
            top = b.top; bottom = b.bottom; ime = in.getInsets(WindowInsets.Type.ime()).bottom;
            insets();
            return WindowInsets.CONSUMED;
        });
        setContentView(box);
        getWindow().getInsetsController().setSystemBarsAppearance(0, WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS);
        web.loadUrl(HOME);
    }

    @Override protected void onDestroy() { pool.shutdownNow(); super.onDestroy(); }

    @Override public void onBackPressed() {
        if (inside()) { web.loadUrl(HOME); return; }
        web.evaluateJavascript("window.back&&back()", r -> { if (!"true".equals(r)) finish(); });
    }

    @Override public void onRequestPermissionsResult(int c, String[] p, int[] r) {
        if (geo != null) geo.invoke(geoFrom, checkSelfPermission(Manifest.permission.ACCESS_COARSE_LOCATION) == PackageManager.PERMISSION_GRANTED, false);
        geo = null;
    }

    @Override protected void onActivityResult(int c, int r, Intent d) {
        if (c != 2 || pick == null) return;
        Uri[] u = null;
        if (r == RESULT_OK && d != null && d.getClipData() != null) {
            u = new Uri[d.getClipData().getItemCount()];
            for (int i = 0; i < u.length; i++) u[i] = d.getClipData().getItemAt(i).getUri();
        } else if (r == RESULT_OK && d != null && d.getData() != null) u = new Uri[]{d.getData()};
        pick.onReceiveValue(u); pick = null;
    }

    private boolean inside() { return web.getUrl() != null && web.getUrl().startsWith("https://" + IN + "/"); }

    /** 첫 화면은 사진이 위쪽 줄 밑까지 차고, 유가네 화면은 돌아가기 줄 아래에 그린다. */
    private void insets() {
        boolean in = inside();
        float d = getResources().getDisplayMetrics().density;
        int x = Math.round(16 * d);
        home.setVisibility(in ? View.VISIBLE : View.GONE);
        home.setPadding(x, top + x, x, x);
        ((View) web.getParent()).setPadding(0, 0, 0, ime > 0 ? ime : in ? bottom : 0);
        if (!ready || in) return;
        web.evaluateJavascript("document.documentElement.style.setProperty('--st','" + Math.round(top / d) + "px');document.documentElement.style.setProperty('--sb','" + (ime > 0 ? 0 : Math.round(bottom / d)) + "px')", null);
    }

    private WebResourceResponse asset(String path) {
        try {
            String e = path.substring(path.lastIndexOf('.') + 1);
            String m = "html".equals(e) ? "text/html" : "json".equals(e) ? "application/json" : "jpg".equals(e) ? "image/jpeg" : "application/octet-stream";
            return new WebResourceResponse(m, m.startsWith("image") ? null : "utf-8", getAssets().open(path.substring(1)));
        } catch (Exception x) {
            return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", null, new ByteArrayInputStream(new byte[0]));
        }
    }

    /** 뉴스와 영상 목록만 받는다. 정해 둔 네 곳이 아니면 받지 않는다. */
    private void feed(String key, String url) {
        String out = "";
        try {
            URL u = new URL(url);
            if ("https".equals(u.getProtocol()) && FEEDS.contains(u.getHost())) {
                HttpURLConnection c = (HttpURLConnection) u.openConnection();
                c.setConnectTimeout(8000); c.setReadTimeout(10000);
                c.setRequestProperty("User-Agent", "Mozilla/5.0 (Linux; Android 14)");
                try (InputStream i = c.getInputStream()) {
                    ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[16384]; int n;
                    while ((n = i.read(b)) > 0 && o.size() < 3000000) o.write(b, 0, n);
                    out = new String(o.toByteArray(), StandardCharsets.UTF_8);
                } finally { c.disconnect(); }
            }
        } catch (Exception e) { out = ""; }
        String js = "window.got&&got(" + JSONObject.quote(key) + "," + JSONObject.quote(out) + ")";
        runOnUiThread(() -> { if (!isDestroyed()) web.evaluateJavascript(js, null); });
    }

    private void go(Uri u) {
        String s = u.getScheme();
        String a = "tel".equals(s) ? Intent.ACTION_DIAL : "sms".equals(s) ? Intent.ACTION_SENDTO : "https".equals(s) ? Intent.ACTION_VIEW : null;
        if (a == null) return;
        try { startActivity(new Intent(a, u)); }
        catch (ActivityNotFoundException e) { Toast.makeText(this, "열 수 있는 앱이 없습니다", Toast.LENGTH_LONG).show(); }
    }
}
