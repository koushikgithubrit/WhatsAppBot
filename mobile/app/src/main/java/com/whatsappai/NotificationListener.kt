package com.whatsappai

import android.service.notification.NotificationListenerService
import android.service.notification.StatusBarNotification
import android.util.Log

class WhatsAppNotificationListener : NotificationListenerService() {
    
    companion object {
        private const val TAG = "WhatsAppListener"
        private const val WHATSAPP_PACKAGE = "com.whatsapp"
    }
    
    override fun onNotificationPosted(sbn: StatusBarNotification) {
        super.onNotificationPosted(sbn)
        
        // Check if notification is from WhatsApp
        if (sbn.packageName == WHATSAPP_PACKAGE) {
            val notification = sbn.notification
            val extras = notification.extras
            
            // Extract message content
            val title = extras?.getCharSequence("android.title")?.toString() ?: ""
            val text = extras?.getCharSequence("android.text")?.toString() ?: ""
            
            Log.d(TAG, "WhatsApp message received: $title - $text")
            
            // Process the message
            processWhatsAppMessage(title, text)
        }
    }
    
    override fun onNotificationRemoved(sbn: StatusBarNotification) {
        super.onNotificationRemoved(sbn)
        // Handle notification removal if needed
    }
    
    private fun processWhatsAppMessage(sender: String, message: String) {
        // Show overlay with suggestion button
        // Or trigger AI processing
        Log.d(TAG, "Processing message from $sender: $message")
        
        // TODO: Trigger suggestion overlay or API call
        // SuggestionOverlay.show(sender, message)
    }
}

