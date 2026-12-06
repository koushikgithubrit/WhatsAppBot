package com.whatsappai

import android.Manifest
import android.content.Intent
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.provider.Settings
import android.speech.RecognizerIntent
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat

class MainActivity : AppCompatActivity() {
    
    private lateinit var statusText: TextView
    private lateinit var enableNotificationBtn: Button
    private lateinit var enableOverlayBtn: Button
    private lateinit var testVoiceBtn: Button
    private lateinit var testApiBtn: Button
    private lateinit var apiClient: ApiClient
    
    companion object {
        private const val REQUEST_NOTIFICATION_ACCESS = 1001
        private const val REQUEST_OVERLAY_PERMISSION = 1002
        private const val REQUEST_MICROPHONE = 1003
        private const val REQUEST_SPEECH_INPUT = 1004
    }
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        
        initializeViews()
        apiClient = ApiClient(this)
        setupClickListeners()
        checkPermissions()
    }
    
    private fun initializeViews() {
        statusText = findViewById(R.id.statusText)
        enableNotificationBtn = findViewById(R.id.enableNotificationBtn)
        enableOverlayBtn = findViewById(R.id.enableOverlayBtn)
        testVoiceBtn = findViewById(R.id.testVoiceBtn)
        testApiBtn = findViewById(R.id.testApiBtn)
    }
    
    private fun setupClickListeners() {
        enableNotificationBtn.setOnClickListener {
            requestNotificationAccess()
        }
        
        enableOverlayBtn.setOnClickListener {
            requestOverlayPermission()
        }
        
        testVoiceBtn.setOnClickListener {
            startVoiceInput()
        }
        
        testApiBtn.setOnClickListener {
            testBackendConnection()
        }
    }
    
    private fun checkPermissions() {
        updateStatus()
        
        // Check notification access
        if (!isNotificationServiceEnabled()) {
            enableNotificationBtn.text = "Enable Notification Access"
        } else {
            enableNotificationBtn.text = "✓ Notification Access Enabled"
            enableNotificationBtn.isEnabled = false
        }
        
        // Check overlay permission
        if (!Settings.canDrawOverlays(this)) {
            enableOverlayBtn.text = "Enable Overlay Permission"
        } else {
            enableOverlayBtn.text = "✓ Overlay Permission Enabled"
            enableOverlayBtn.isEnabled = false
        }
        
        // Check microphone permission
        if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO)
            != android.content.pm.PackageManager.PERMISSION_GRANTED) {
            testVoiceBtn.text = "Grant microphone and try voice input"
        } else {
            testVoiceBtn.text = "Try voice input"
            testVoiceBtn.isEnabled = true
        }
    }
    
    private fun updateStatus() {
        val status = StringBuilder()
        status.append("App Status:\n\n")
        
        status.append("Notification Access: ")
        status.append(if (isNotificationServiceEnabled()) "✓ Enabled" else "✗ Disabled")
        status.append("\n")
        
        status.append("Overlay Permission: ")
        status.append(if (Settings.canDrawOverlays(this)) "✓ Enabled" else "✗ Disabled")
        status.append("\n")
        
        status.append("Microphone: ")
        status.append(if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO)
            == android.content.pm.PackageManager.PERMISSION_GRANTED) "✓ Enabled" else "✗ Disabled")
        status.append("\n")
        
        statusText.text = status.toString()
    }
    
    private fun requestNotificationAccess() {
        val intent = Intent(Settings.ACTION_NOTIFICATION_LISTENER_SETTINGS)
        startActivityForResult(intent, REQUEST_NOTIFICATION_ACCESS)
    }
    
    private fun requestOverlayPermission() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
            if (!Settings.canDrawOverlays(this)) {
                val intent = Intent(
                    Settings.ACTION_MANAGE_OVERLAY_PERMISSION,
                    Uri.parse("package:$packageName")
                )
                startActivityForResult(intent, REQUEST_OVERLAY_PERMISSION)
            }
        }
    }
    
    private fun startVoiceInput() {
        // Request microphone permission if not granted
        if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO)
            != android.content.pm.PackageManager.PERMISSION_GRANTED) {
            ActivityCompat.requestPermissions(
                this,
                arrayOf(Manifest.permission.RECORD_AUDIO),
                REQUEST_MICROPHONE
            )
            return
        }
        
        // Start speech recognition
        val intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).apply {
            putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
            putExtra(RecognizerIntent.EXTRA_LANGUAGE, "hi-IN") // Hindi, can be changed
            putExtra(RecognizerIntent.EXTRA_PROMPT, "Speak your message...")
        }
        
        try {
            startActivityForResult(intent, REQUEST_SPEECH_INPUT)
        } catch (e: Exception) {
            Toast.makeText(this, "Speech recognition not available", Toast.LENGTH_SHORT).show()
        }
    }
    
    private fun testBackendConnection() {
        testApiBtn.isEnabled = false
        apiClient.checkBackend(object : ApiClient.ApiCallback {
            override fun onSuccess(result: Any) = runOnUiThread {
                testApiBtn.isEnabled = true
                Toast.makeText(this@MainActivity, result.toString(), Toast.LENGTH_SHORT).show()
            }

            override fun onError(error: String) = runOnUiThread {
                testApiBtn.isEnabled = true
                Toast.makeText(this@MainActivity, error, Toast.LENGTH_LONG).show()
            }
        })
    }
    
    private fun isNotificationServiceEnabled(): Boolean {
        val enabledNotificationListeners = Settings.Secure.getString(
            contentResolver,
            "enabled_notification_listeners"
        )
        return enabledNotificationListeners?.contains(packageName) == true
    }
    
    override fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?) {
        super.onActivityResult(requestCode, resultCode, data)
        
        when (requestCode) {
            REQUEST_SPEECH_INPUT -> {
                if (resultCode == RESULT_OK && data != null) {
                    val results = data.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS)
                    if (results != null && results.isNotEmpty()) {
                        val spokenText = results[0]
                        // Process the spoken text
                        processVoiceInput(spokenText)
                    }
                }
            }
        }
        
        checkPermissions()
    }
    
    override fun onRequestPermissionsResult(
        requestCode: Int,
        permissions: Array<out String>,
        grantResults: IntArray
    ) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults)
        
        when (requestCode) {
            REQUEST_MICROPHONE -> {
                if (grantResults.isNotEmpty() && grantResults[0] == android.content.pm.PackageManager.PERMISSION_GRANTED) {
                    startVoiceInput()
                } else {
                    Toast.makeText(this, "Microphone permission required for voice input", Toast.LENGTH_SHORT).show()
                }
            }
        }
        
        checkPermissions()
    }
    
    private fun processVoiceInput(text: String) {
        Toast.makeText(this, "Processing your message...", Toast.LENGTH_SHORT).show()
        apiClient.processVoice(text, "auto", object : ApiClient.ApiCallback {
            override fun onSuccess(result: Any) = runOnUiThread {
                val response = result as? VoiceResponse
                val message = response?.let {
                    "${it.translation}\n\n${it.suggestions.joinToString("\n\n")}"
                } ?: result.toString()
                androidx.appcompat.app.AlertDialog.Builder(this@MainActivity)
                    .setTitle("Suggested message")
                    .setMessage(message)
                    .setPositiveButton("OK", null)
                    .show()
            }

            override fun onError(error: String) = runOnUiThread {
                Toast.makeText(this@MainActivity, error, Toast.LENGTH_LONG).show()
            }
        })
    }
}

