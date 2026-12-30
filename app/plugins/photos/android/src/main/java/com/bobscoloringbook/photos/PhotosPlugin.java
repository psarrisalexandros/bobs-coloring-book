package com.bobscoloringbook.photos;

import android.content.ContentResolver;
import android.content.ContentValues;
import android.net.Uri;
import android.os.Build;
import android.os.Environment;
import android.provider.MediaStore;
import android.util.Base64;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import java.io.IOException;
import java.io.OutputStream;

/**
 * save({ data: base64 of a JPEG, name }): adds it to the phone's gallery, in its own album. The picture stays there when the app is removed.
 * From Android 10 on this needs no permission. On older phones it answers "old", and the app opens the share menu instead.
 */
@CapacitorPlugin(name = "Photos")
public class PhotosPlugin extends Plugin {

    @PluginMethod
    public void save(PluginCall call) {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.Q) {
            call.reject("old");
            return;
        }
        String text = call.getString("data");
        if (text == null) {
            call.reject("no picture");
            return;
        }
        ContentResolver resolver = getContext().getContentResolver();
        Uri place = null;
        try {
            byte[] data = Base64.decode(text, Base64.DEFAULT);
            ContentValues about = new ContentValues();
            about.put(MediaStore.Images.Media.DISPLAY_NAME, call.getString("name", "picture.jpg"));
            about.put(MediaStore.Images.Media.MIME_TYPE, "image/jpeg");
            about.put(MediaStore.Images.Media.RELATIVE_PATH, Environment.DIRECTORY_PICTURES + "/Bobs Coloring Book");
            about.put(MediaStore.Images.Media.IS_PENDING, 1);
            place = resolver.insert(MediaStore.Images.Media.getContentUri(MediaStore.VOLUME_EXTERNAL_PRIMARY), about);
            if (place == null) throw new IOException("no place for it");
            try (OutputStream out = resolver.openOutputStream(place)) {
                if (out == null) throw new IOException("cannot write");
                out.write(data);
            }
            ContentValues done = new ContentValues();
            done.put(MediaStore.Images.Media.IS_PENDING, 0);
            resolver.update(place, done, null, null);
            call.resolve();
        } catch (Exception e) {
            if (place != null) {
                try {
                    resolver.delete(place, null, null);
                } catch (Exception ignored) {}
            }
            call.reject("not saved", e);
        }
    }
}
