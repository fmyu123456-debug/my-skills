package kr.malp.dad;

import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.graphics.Insets;
import android.net.Uri;
import android.os.Bundle;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.webkit.JavascriptInterface;
import android.webkit.WebResourceRequest;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

/** 화면은 모두 앱 안의 index.html. 전화와 문자는 폰의 앱을 열어 줄 뿐 직접 걸거나 보내지 않는다. 권한은 하나도 쓰지 않는다. */
public class MainActivity extends Activity {
    private WebView web;
    private int top, bottom;
    private boolean ready;

    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().setDecorFitsSystemWindows(false);
        web = new WebView(this);
        web.getSettings().setJavaScriptEnabled(true);
        web.getSettings().setDomStorageEnabled(true);
        web.getSettings().setTextZoom(100);
        web.setOverScrollMode(WebView.OVER_SCROLL_NEVER);
        web.addJavascriptInterface(new Object() {
            @JavascriptInterface public void open(String u) { runOnUiThread(() -> go(Uri.parse(u))); }
        }, "App");
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { go(r.getUrl()); return true; }
            @Override public void onPageFinished(WebView v, String url) { ready = true; insets(); }
        });
        web.setOnApplyWindowInsetsListener((v, in) -> {
            Insets b = in.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout());
            Insets k = in.getInsets(WindowInsets.Type.ime());
            float d = getResources().getDisplayMetrics().density;
            top = Math.round(b.top / d); bottom = k.bottom > 0 ? 0 : Math.round(b.bottom / d);
            v.setPadding(0, 0, 0, k.bottom);
            insets();
            return WindowInsets.CONSUMED;
        });
        setContentView(web);
        getWindow().getInsetsController().setSystemBarsAppearance(0, WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS);
        web.loadUrl("file:///android_asset/index.html");
    }

    @Override public void onBackPressed() {
        web.evaluateJavascript("window.back&&back()", r -> { if (!"true".equals(r)) finish(); });
    }

    private void insets() {
        if (ready) web.evaluateJavascript("document.documentElement.style.setProperty('--st','" + top + "px');document.documentElement.style.setProperty('--sb','" + bottom + "px')", null);
    }

    private void go(Uri u) {
        String s = u.getScheme();
        String a = "tel".equals(s) ? Intent.ACTION_DIAL : "sms".equals(s) ? Intent.ACTION_SENDTO : "https".equals(s) ? Intent.ACTION_VIEW : null;
        if (a == null) return;
        try { startActivity(new Intent(a, u)); }
        catch (ActivityNotFoundException e) { Toast.makeText(this, "열 수 있는 앱이 없습니다", Toast.LENGTH_LONG).show(); }
    }
}
