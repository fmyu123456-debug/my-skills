package kr.malp.app;

import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.graphics.Insets;
import android.net.Uri;
import android.os.Bundle;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;
import java.io.ByteArrayInputStream;

/** 첫 화면은 Live가 받아 둔 index.html, 도구는 로그인되어 있는 크롬(커스텀 탭)으로 연다. 권한은 인터넷 하나만 쓴다. */
public class MainActivity extends Activity {
    private static final String TOOL = "https://claude.ai/artifact/";
    private static final int APP = 5; // AndroidManifest의 versionCode와 같게
    private static final String CT = "android.support.customtabs.extra.";
    private static final String HOME = "https://malp.invalid/";
    private WebView web;
    private Live live;
    private long checked;
    private int top, bottom;
    private boolean ready;

    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().setDecorFitsSystemWindows(false);
        live = new Live(getApplicationContext());
        web = new WebView(this);
        web.getSettings().setJavaScriptEnabled(true);
        web.setBackgroundColor(0);
        web.setOverScrollMode(WebView.OVER_SCROLL_NEVER);
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                if (r.getUrl().toString().equals(HOME + "refresh")) check(true); else openTool(r.getUrl());
                return true;
            }
            @Override public void onPageFinished(WebView v, String url) { ready = true; applyInsets(); }
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
                String u = r.getUrl().toString();
                if (u.startsWith("data:")) return null;
                String f = u.startsWith(HOME) ? r.getUrl().getLastPathSegment() : null;
                String type = f == null ? "text/plain" : f.endsWith(".html") ? "text/html" : f.endsWith(".webp") ? "image/webp" : "font/woff2";
                try { if (f != null) return new WebResourceResponse(type, f.endsWith(".html") ? "UTF-8" : null, live.open(f)); }
                catch (java.io.IOException none) { /* 아래에서 빈 답 */ }
                return new WebResourceResponse("text/plain", "UTF-8", 404, "Not Found", null, new ByteArrayInputStream(new byte[0]));
            }
        });
        web.setOnApplyWindowInsetsListener((v, in) -> {
            Insets b = in.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout());
            float d = getResources().getDisplayMetrics().density;
            top = Math.round(b.top / d); bottom = Math.round(b.bottom / d);
            applyInsets();
            return WindowInsets.CONSUMED;
        });
        setContentView(web);
        int light = WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS; // 맨 위 사진이 늘 밝다
        getWindow().getInsetsController().setSystemBarsAppearance(light, light);
        web.getSettings().setCacheMode(android.webkit.WebSettings.LOAD_NO_CACHE);
        web.loadUrl(HOME + "index.html");
        if (state == null) openTool(getIntent().getData());
    }

    /** 앱을 열거나 돌아올 때마다 새 화면이 있는지 본다(1분에 한 번까지). */
    @Override protected void onStart() {
        super.onStart();
        long now = android.os.SystemClock.elapsedRealtime();
        if (checked == 0 || now - checked >= 60000) check(false);
    }

    /** asked: 새로 고침 단추를 눌렀을 때. 결과를 화면에 알린다. */
    private void check(boolean asked) {
        checked = android.os.SystemClock.elapsedRealtime();
        new Thread(() -> {
            int r = live.update(APP);
            if (r == 0) live.clean();
            runOnUiThread(() -> {
                if (isDestroyed()) return;
                if (r == 1) { ready = false; web.clearCache(true); web.reload(); }
                else if (asked) web.evaluateJavascript("window.malpDone&&malpDone()", null);
                if (asked) Toast.makeText(this, r == 1 ? "새 화면으로 바꿨어요" : r == 0 ? "지금이 최신 화면이에요" : "인터넷 연결을 확인해 주세요", Toast.LENGTH_SHORT).show();
            });
        }).start();
    }

    @Override protected void onNewIntent(Intent i) { super.onNewIntent(i); openTool(i.getData()); }

    private void applyInsets() {
        if (ready) web.evaluateJavascript("document.documentElement.style.cssText='--st:" + top + "px;--sb:" + bottom + "px';document.documentElement.dataset.app=" + APP, null);
    }

    private void openTool(Uri u) {
        if (u == null || !(u.toString().startsWith(TOOL) || u.toString().startsWith("https://drive.google.com/file/d/"))) return;
        Bundle x = new Bundle();
        x.putBinder(CT + "SESSION", null);
        Intent i = new Intent(Intent.ACTION_VIEW, u).putExtras(x)
            .putExtra(CT + "TITLE_VISIBILITY", 1)
            .putExtra(CT + "ENABLE_URLBAR_HIDING", true);
        try { startActivity(new Intent(i).setPackage("com.android.chrome")); }
        catch (ActivityNotFoundException noChrome) {
            try { startActivity(i); }
            catch (ActivityNotFoundException none) { Toast.makeText(this, "크롬을 먼저 깔아 주세요", Toast.LENGTH_LONG).show(); }
        }
    }
}
