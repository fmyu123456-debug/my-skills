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
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

/** 첫 화면은 앱 안의 index.html, 도구는 로그인되어 있는 크롬(커스텀 탭)으로 연다. 권한은 하나도 쓰지 않는다. */
public class MainActivity extends Activity {
    private static final String TOOL = "https://claude.ai/artifact/";
    private static final String SHEET = "https://docs.google.com/spreadsheets/";
    private static final String CT = "android.support.customtabs.extra.";
    private WebView web;
    private int top, bottom;
    private boolean ready;

    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().setDecorFitsSystemWindows(false);
        web = new WebView(this);
        web.getSettings().setJavaScriptEnabled(true);
        web.setBackgroundColor(0);
        web.setOverScrollMode(WebView.OVER_SCROLL_NEVER);
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { openTool(r.getUrl()); return true; }
            @Override public void onPageFinished(WebView v, String url) { ready = true; applyInsets(); }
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
        web.loadUrl("file:///android_asset/index.html");
        if (state == null) openTool(getIntent().getData());
    }

    @Override protected void onNewIntent(Intent i) { super.onNewIntent(i); openTool(i.getData()); }

    private void applyInsets() {
        if (ready) web.evaluateJavascript("document.documentElement.style.cssText='--st:" + top + "px;--sb:" + bottom + "px'", null);
    }

    private void openTool(Uri u) {
        if (u == null || !(u.toString().startsWith(TOOL) || u.toString().startsWith(SHEET))) return;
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
