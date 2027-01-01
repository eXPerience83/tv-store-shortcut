package io.github.experience83.tvstoreshortcut;

import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.os.Bundle;
import android.widget.Toast;

public final class ShortcutActivity extends Activity {
  private static final String STORE = "com.android.vending";

  @Override
  protected void onCreate(Bundle savedInstanceState) {
    super.onCreate(savedInstanceState);
    try {
      PackageManager packages = getPackageManager();
      if (!launch(packages.getLeanbackLaunchIntentForPackage(STORE))
          && !launch(packages.getLaunchIntentForPackage(STORE))
          && !launch(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_APP_MARKET))) {
        Toast.makeText(this, R.string.store_unavailable, Toast.LENGTH_SHORT).show();
      }
    } finally {
      finish();
    }
  }

  private boolean launch(Intent intent) {
    if (intent == null) {
      return false;
    }
    try {
      startActivity(intent.setPackage(STORE).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
      return true;
    } catch (ActivityNotFoundException | SecurityException unavailable) {
      return false;
    }
  }
}
